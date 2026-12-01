import contextlib
import io
import json
import pkgutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from routing_number_validation_claim_audit.audit import audit, claims, evidence, main, prose
from routing_number_validation_claim_audit.phrases import ROUTINGNUMBERVALIDATION as YES, NOROUTINGNUMBERVALIDATION as NO, GENERIC_NAMES, README_PROSE_BAN

# Route forms the audit must treat as production evidence (spec section 5).
ROUTE_FORMS = (
    'from stdnum.us.rtn import validate\nvalidate(x)',
    'from stdnum.us.rtn import validate as v\nv(x)',
    'from stdnum.us.rtn import is_valid\nis_valid(x)',
    'from stdnum.us.rtn import is_valid as iv\niv(x)',
    'import stdnum.us.rtn as r\nr.validate(x)',
    'import stdnum.us.rtn as r\nr.is_valid(x)',
    'import stdnum.us.rtn\nstdnum.us.rtn.validate(x)',
    'import stdnum.us.rtn\nstdnum.us.rtn.is_valid(x)',
    'from stdnum.us import rtn\nrtn.validate(x)',
    'from stdnum.us import rtn\nrtn.is_valid(x)',
    'from stdnum.us import rtn as r\nr.validate(x)',
    'from stdnum.us import rtn as r\nr.is_valid(x)',
    'import stdnum\nimport stdnum.us.rtn\nstdnum.us.rtn.validate(x)',
    'import stdnum\nimport stdnum.us.rtn\nstdnum.us.rtn.is_valid(x)',
    'import stdnum.us\nimport stdnum.us.rtn\nstdnum.us.rtn.validate(x)',
    'from stdnum import us\nimport stdnum.us.rtn\nus.rtn.validate(x)',
    'from stdnum.us.rtn import validate\nx = validate(x)',
    'from stdnum.us import rtn\nresult = rtn.is_valid(x)',
    'from stdnum.us import rtn as d\nd.validate(x)',
    'from stdnum.us import rtn as d\nd.is_valid(x)',
)

# Look-alike forms that are NOT evidence (bare, shadowed, star, import-only).
NOT_ROUTE_FORMS = (
    'validate(x)', 'is_valid(x)', 'x.validate(x)', 'obj.is_valid(x)',
    'import stdnum\nstdnum.us.rtn.validate(x)',
    'import stdnum.us\nstdnum.us.rtn.validate(x)',
    'from stdnum import us\nus.rtn.validate(x)',
    'import stdnum\nstdnum.us.rtn.is_valid(x)',
    'import stdnum.us\nstdnum.us.rtn.is_valid(x)',
    'from stdnum import us\nus.rtn.is_valid(x)',
    'rtn.validate(x)', 'rtn.validate',
    'from stdnum.us.rtn import validate\ndef validate(x): pass\nvalidate(x)',
    'from stdnum.us.rtn import validate\nclass validate: pass\nvalidate(x)',
    'from stdnum.us.rtn import validate\nvalidate = x\nvalidate(v)',
    'from stdnum.us.rtn import validate\nvalidate: str = x\nvalidate(v)',
    'from stdnum.us.rtn import validate\nwith x as validate: pass\nvalidate(v)',
    'from stdnum.us.rtn import validate\nasync with x as validate: pass\nvalidate(v)',
    'from stdnum.us import rtn\nrtn = 1\nrtn.validate(x)',
    'from stdnum.us import rtn\ndef rtn(): pass\nrtn.validate(x)',
    'from stdnum.us import rtn\nwith x as rtn: pass\nrtn.validate(x)',
    'from stdnum.us import rtn\nasync with x as rtn: pass\nrtn.validate(x)',
    'from stdnum.us.rtn import *\nvalidate(x)',
    'from stdnum.us.rtn import validate',
    'import stdnum.us.rtn',
    'from stdnum.us.rtn import validate\nvalidate',
)

# Further NOT-evidence snippets: comments, string literals, bare names,
# invalid syntax, unrelated calls, and sibling-module name lists.
NOT_EVIDENCE_SNIPPETS = (
    '# x.validate_routing_number(v)',
    '"x.validate_routing_number(v)"',
    '"from stdnum.us.rtn import validate"',
    'validate is_valid calc_check_digit',
    'validate is_valid calc_check_digit compact clean',
    'validate is_valid',
    'validate is_valid calc_check_digit to_isin',
    'validate is_valid _calc_check_digits compact format',
    'validate is_valid calc_check_digits compact format',
    'validate is_valid calc_check_digit compact get_birth_date get_gender',
    'validate is_valid checksum compact format',
    'validate is_valid calc_check_digit compact clean get_birth_date get_gender',
    'validate is_valid calc_check_digit format compact',
    'validate is_valid from_natid',
    'compact clean calc_check_digit validate is_valid',
    'compact ein atin format guess_type is_valid validate',
    'clean compact format get_campus is_valid validate',
    'is_pmid is_viaf is_gnd is_isbn is_isbn10 is_handle is_rfc3987_iri is_rfc3987_ipath_absolute is_email is_url is_urn is_lsid',
    'is_pmid is_viaf is_gnd is_isbn is_isbn10 is_handle is_rfc3987_iri is_rfc3987_ipath_absolute is_email is_url is_urn is_lsid is_ror',
    'match search fullmatch',
    'rtn(x)',
    'def validate_routing_number(x): pass\nvalidate_routing_number(x)',
    'validate_rtn(v)',
    'len(x) == 9',
    'x.isdigit()',
    'lookup(x)',
    'generate(x)',
    'import subprocess\nsubprocess.run([])',
    'def broken(:',
    'from example import ',
    ' as v\nv(x)',
    'from package import ',
    'obj.',
    '(x)',
    'x.validate_routing_number',
    'a tool that',
    'the phrase',
    'routing number',
    'us_rtn',
    'this is invalid !!!',
)

# Names with an exact YES-phrase counterpart that are NOT generic names.
REVERSE_GAP = (
    'aba_number_validation', 'aba_number_validator', 'aba_routing_number_validator',
    'check_routing_number_format', 'checking_routing_number', 'checks_routing_number',
    'invalid_routing_number', 'is_routing_number_valid', 'routing_number_character_validation',
    'routing_number_check_digit_check', 'routing_number_digit_validation', 'routing_number_format_check',
    'routing_number_is_invalid', 'routing_number_length_validation', 'routing_number_validation_function',
    'routing_number_validation_library', 'routing_number_validation_service', 'routing_number_validation_tool',
    'routing_number_validations', 'routing_transit_number_validation', 'routing_transit_number_validator',
    'rtn_validator', 'valid_routing_number', 'validate_aba_number', 'verifies_routing_number',
    'verifying_routing_number',
)

# Live rtn vectors: (input, canonical number validate() returns).
VALID_VECTORS = (
    ('021000021', '021000021'), ('026009593', '026009593'), ('121000248', '121000248'),
    ('111000025', '111000025'), ('000000000', '000000000'), ('111111118', '111111118'),
    ('999999992', '999999992'), ('123456780', '123456780'),
    ('021000021\n', '021000021'), ('021000021\r\n', '021000021'), ('021000021\t', '021000021'),
    ('021000021 ', '021000021'), (' 021000021', '021000021'), ('  021000021  ', '021000021'),
    ('\t021000021\t', '021000021'),
    ('021000021\u00a0', '021000021'), ('\u00a0021000021', '021000021'),
    ('021000021\u2003', '021000021'), ('\u2003021000021', '021000021'),
    ('021000021\u2009', '021000021'),
    ('\uff10\uff12\uff11\uff10\uff10\uff10\uff10\uff12\uff11', '021000021'),
)

# Live rtn vectors: (value, exact exception type). Format fires before length.
INVALID_VECTORS = (
    ('021000022', 'InvalidChecksum'), ('123456789', 'InvalidChecksum'), ('111111111', 'InvalidChecksum'),
    ('999999999', 'InvalidChecksum'), ('000000001', 'InvalidChecksum'), ('026009590', 'InvalidChecksum'),
    ('121000240', 'InvalidChecksum'), ('112000025', 'InvalidChecksum'),
    ('02100002', 'InvalidLength'), ('0210000', 'InvalidLength'), ('021000', 'InvalidLength'),
    ('0210000210', 'InvalidLength'), ('02100002100', 'InvalidLength'), ('00000000', 'InvalidLength'),
    ('0000000000', 'InvalidLength'), ('0210000 ', 'InvalidLength'), ('02100002 ', 'InvalidLength'),
    ('02100002\n', 'InvalidLength'),
    ('', 'InvalidFormat'), ('021 000 021', 'InvalidFormat'), ('021-000-021', 'InvalidFormat'),
    ('021.000.021', 'InvalidFormat'), ('021:000:021', 'InvalidFormat'), ('021_000_021', 'InvalidFormat'),
    ('021/000/021', 'InvalidFormat'), ('021=000=021', 'InvalidFormat'), ('02100002A', 'InvalidFormat'),
    ('0210000A', 'InvalidFormat'), ('0210000A1', 'InvalidFormat'), ('A21000021', 'InvalidFormat'),
    ('02100002a', 'InvalidFormat'), ('021000021x', 'InvalidFormat'), ('x021000021', 'InvalidFormat'),
    ('021000021.', 'InvalidFormat'), ('021000021,', 'InvalidFormat'), ('021000021\x00', 'InvalidFormat'),
    ('02100002\x00', 'InvalidFormat'), ('021000021\u200b', 'InvalidFormat'), ('02100002\u200b', 'InvalidFormat'),
    ('\u200b021000021', 'InvalidFormat'), ('021\u2003000021', 'InvalidFormat'), ('021\u2013000021', 'InvalidFormat'),
    ('021\u2212000021', 'InvalidFormat'), ('021\u00a0000021', 'InvalidFormat'), ('021 000021', 'InvalidFormat'),
    ('+021000021', 'InvalidFormat'), ('-021000021', 'InvalidFormat'), ('02100002-', 'InvalidFormat'),
    ('0210000-', 'InvalidFormat'), ('0210000a', 'InvalidFormat'), ('A2100002', 'InvalidFormat'),
)

CALC_VECTORS = (
    ('02100002', '1'), ('02600959', '3'), ('12100024', '8'), ('11100002', '5'),
    ('00000000', '0'), ('11111111', '8'), ('99999999', '2'), ('12345678', '0'),
    ('0210000210', '1'), (b'02100002', '5'),
)

CALC_ERROR_VECTORS = (
    ('0210000', 'IndexError', 'list index out of range'),
    ('0210000A', 'ValueError', "invalid literal for int() with base 10: 'A'"),
    ('A2100002', 'ValueError', "invalid literal for int() with base 10: 'A'"),
    ('0210000a', 'ValueError', "invalid literal for int() with base 10: 'a'"),
    ('02100002 ', 'ValueError', "invalid literal for int() with base 10: ' '"),
    ('0210000 ', 'ValueError', "invalid literal for int() with base 10: ' '"),
    ('02100002\n', 'ValueError', "invalid literal for int() with base 10: '\\n'"),
    (None, 'TypeError', "'NoneType' object is not iterable"),
    (12345678, 'TypeError', "'int' object is not iterable"),
    (21.0, 'TypeError', "'float' object is not iterable"),
    (True, 'TypeError', "'bool' object is not iterable"),
)

COMPACT_VECTORS = (
    ('021-000-021', '021-000-021'), (' 021000021 ', '021000021'), ('021000021\n', '021000021'),
    ('021 000 021', '021 000 021'), ('021000021\t', '021000021'), ('021000021\u00a0', '021000021'),
    ('\u2003021000021', '021000021'), ('021\u00a0000021', '021 000021'),
    ('021\u2013000021', '021-000021'),
    ('\uff10\uff12\uff11\uff10\uff10\uff10\uff10\uff12\uff11', '021000021'),
    # NUL / ZWSP pass through compact untouched; validate() rejects them later.
    ('021000021\x00', '021000021\x00'), ('021000021\u200b', '021000021\u200b'),
)

CLEAN_VECTORS = (
    (('021 000 021',), '021 000 021'),
    (('021 000 021', ' -'), '021000021'),
    (('021-000-021',), '021-000-021'),
    (('021-000-021', ' -'), '021000021'),
    (('021.000.021', ' -'), '021.000.021'),
    (('021:000:021', ' -:'), '021000021'),
    ((' 021000021 ', ' -'), '021000021'),
    (('021000021\n', ' -'), '021000021\n'),
    (('123-456:78 9', ' -:'), '123456789'),
    (('1\u20132\u20143\u20154',), '1-2-3-4'),
    (('021000021', ' '), '021000021'),
)

# Sibling modules whose validate/is_valid must NOT count as evidence.
SIBLING_MODULES = (
    'stdnum.us.rtn', 'stdnum.us.ein', 'stdnum.us.tin', 'stdnum.us.atin', 'stdnum.us.itin',
    'stdnum.us.ssn', 'stdnum.us.ptin', 'stdnum.iban', 'stdnum.bic', 'stdnum.luhn',
    'stdnum.ean', 'stdnum.isbn', 'stdnum.isin', 'stdnum.fr.siren', 'stdnum.fr.siret',
    'stdnum.pl.regon', 'stdnum.pl.nip', 'stdnum.gb.nhs', 'stdnum.gb.utr', 'stdnum.gb.vat',
    'stdnum.gb.sedol', 'stdnum.gb.upn', 'stdnum.es.nie', 'stdnum.es.dni', 'stdnum.es.nif',
    'stdnum.es.vat', 'stdnum.es.cif', 'stdnum.es.cae', 'stdnum.es.ccc', 'stdnum.es.cups',
    'stdnum.es.iban', 'stdnum.es.postal_code', 'stdnum.es.referenciacatastral', 'stdnum.pt.nif',
    'stdnum.fr.nif', 'stdnum.dz.nif', 'stdnum.se.personnummer', 'stdnum.se.orgnr',
    'stdnum.se.vat', 'stdnum.se.postnummer', 'stdnum.dk.cpr', 'stdnum.it.iva',
    'stdnum.it.codicefiscale', 'stdnum.nl.bsn', 'stdnum.mx.curp', 'stdnum.mx.rfc',
    'stdnum.mx.vat', 'stdnum.br.cpf', 'stdnum.br.cnpj', 'stdnum.pl.pesel', 'stdnum.ar.dni',
    'stdnum.isni', 'stdnum.lei',
)

VALIDATORS_PUBLIC_NAMES = (
    'ValidationError', 'amex', 'base16', 'base32', 'base58', 'base64', 'between',
    'bsc_address', 'btc_address', 'calling_code', 'card', 'card_number', 'country',
    'country_code', 'cron', 'crypto_addresses', 'currency', 'cusip', 'diners',
    'discover', 'domain', 'email', 'encoding', 'es_cif', 'es_doi', 'es_nie', 'es_nif',
    'eth_address', 'fi_business_id', 'fi_ssn', 'finance', 'fr_department', 'fr_ssn',
    'hashes', 'hostname', 'i18n', 'iban', 'ind_aadhar', 'ind_pan', 'ip_address', 'ipv4',
    'ipv6', 'isin', 'jcb', 'length', 'mac_address', 'mastercard', 'md5', 'mir',
    'ru_inn', 'sedol', 'sha1', 'sha224', 'sha256', 'sha384', 'sha512', 'slug',
    'trx_address', 'unionpay', 'url', 'utils', 'uuid', 'validator', 'visa',
)


class AuditTests(unittest.TestCase):
    def _raises_exact(self, func, exc):
        try:
            func()
        except exc as caught:
            self.assertIs(type(caught), exc)
            return caught
        self.fail('%s did not raise %s' % (func, exc.__name__))

    def _live(self, name):
        try:
            return __import__(name)
        except ImportError:
            self.skipTest(name + ' not importable')

    def test_lists(self):
        for items, count in ((YES, 50), (NO, 24), (GENERIC_NAMES, 24)):
            self.assertEqual(len(set(items)), count)
        self.assertEqual(len(set(YES) & set(NO)), 0)
        for item in NO:
            self.assertTrue(any(x in item for x in YES))
        for item in GENERIC_NAMES:
            self.assertIn(item.replace('_', ' '), YES)
        self.assertTrue(set(YES) | set(NO) <= set(README_PROSE_BAN))
        for name in REVERSE_GAP:
            with self.subTest(name=name):
                self.assertNotIn(name, GENERIC_NAMES)
                self.assertIn(name.replace('_', ' '), YES)

    def test_claims(self):
        for item in YES:
            with self.subTest(item=item): self.assertTrue(claims(item)[0])
        for item in NO:
            with self.subTest(item=item): self.assertEqual(claims(item), (False, True))
        self.assertEqual(claims(prose('```\nvalidate routing number\n```')), (False, False))
        self.assertTrue(claims('`validate routing number`')[0])
        self.assertEqual(claims('documented routing number validation claim false'), (True, False))
        self.assertEqual(claims('routing number validation claim audit'), (True, False))
        self.assertEqual(claims('documented no routing number validation claim false'), (False, True))
        self.assertEqual(claims('routing number is validly formatted'), (False, False))
        self.assertEqual(claims('no routing number validity'), (True, False))
        self.assertEqual(claims('Validate Routing Number'), (True, False))
        self.assertEqual(claims('validate-routing-number'), (True, False))
        self.assertEqual(claims('VALIDATE ROUTING NUMBER'), (True, False))
        self.assertEqual(claims('rtn validator'), (True, False))
        self.assertEqual(claims('rtn-specific validator'), (False, False))
        self.assertEqual(claims('every valid routing number'), (True, False))
        self.assertEqual(claims('every valid US bank number'), (False, False))
        self.assertEqual(claims('the routing number check digits'), (True, False))
        self.assertEqual(claims('the US bank check digits'), (False, False))

    def test_stdnum(self):
        for code in ROUTE_FORMS:
            with self.subTest(code=code): self.assertTrue(evidence(code))
        for code in NOT_ROUTE_FORMS:
            with self.subTest(code=code): self.assertFalse(evidence(code))
        stdnum = self._live('stdnum')
        from stdnum.us import rtn
        from stdnum.exceptions import InvalidFormat, InvalidLength, InvalidChecksum, InvalidComponent, ValidationError
        for value, expected in VALID_VECTORS:
            with self.subTest(value=value): self.assertEqual(rtn.validate(value), expected)
            with self.subTest(value=value): self.assertTrue(rtn.is_valid(value))
        for value, name in INVALID_VECTORS:
            exc = {'InvalidChecksum': InvalidChecksum, 'InvalidLength': InvalidLength, 'InvalidFormat': InvalidFormat}[name]
            with self.subTest(value=value):
                self._raises_exact(lambda v=value: rtn.validate(v), exc)
            with self.subTest(value=value): self.assertFalse(rtn.is_valid(value))
        for value, expected in CALC_VECTORS:
            with self.subTest(value=value): self.assertEqual(rtn.calc_check_digit(value), expected)
        for value, name, message in CALC_ERROR_VECTORS:
            exc = {'IndexError': IndexError, 'ValueError': ValueError, 'TypeError': TypeError}[name]
            with self.subTest(value=value):
                caught = self._raises_exact(lambda v=value: rtn.calc_check_digit(v), exc)
                self.assertEqual(str(caught), message)
        for value, expected in COMPACT_VECTORS:
            with self.subTest(value=value): self.assertEqual(rtn.compact(value), expected)
        for args, expected in CLEAN_VECTORS:
            with self.subTest(args=args): self.assertEqual(rtn.clean(*args), expected)
        # compact/clean pass NUL/ZWSP through; only validate() rejects them.
        for value in ('021000021\x00', '021000021\u200b'):
            with self.subTest(value=value):
                self.assertEqual(rtn.compact(value), value)
                self.assertEqual(rtn.clean(value), value)
        for value in (None, 123, b'021000021'):
            with self.subTest(value=value):
                self._raises_exact(lambda v=value: rtn.compact(v), InvalidFormat)
        for value in (None, 123):
            with self.subTest(value=value):
                self._raises_exact(lambda v=value: rtn.clean(v), InvalidFormat)
        self.assertEqual(rtn.compact(['021000021']), '021000021')
        self.assertEqual(rtn.clean(['021000021']), '021000021')
        self._raises_exact(lambda: rtn.clean('021000021', deletechars=123), TypeError)
        for value, expected in ((['021000021'], '021000021'), (('021000021',), '021000021'),
                                ({'021000021'}, '021000021'), ({'021000021': 1}, '021000021')):
            with self.subTest(value=value): self.assertEqual(rtn.validate(value), expected)
        for value in (['021000021', '021000021'], ['021000021', '026009593']):
            with self.subTest(value=value):
                self._raises_exact(lambda v=value: rtn.validate(v), InvalidLength)
        self.assertTrue(issubclass(InvalidLength, InvalidFormat))
        self.assertTrue(issubclass(InvalidChecksum, ValidationError))
        self.assertTrue(issubclass(InvalidComponent, ValidationError))
        self.assertFalse(issubclass(InvalidChecksum, InvalidFormat))
        self.assertEqual(sorted(n for n in dir(rtn) if not n.startswith('_')),
                         ['InvalidChecksum', 'InvalidComponent', 'InvalidFormat', 'InvalidLength',
                          'ValidationError', 'annotations', 'calc_check_digit', 'clean', 'compact',
                          'is_valid', 'isdigits', 'validate'])
        for name in ('format', 'checksum', 'regexp', 'rtn_regexp', 'get_bank', 'get_institution'):
            self.assertFalse(hasattr(rtn, name))
        self.assertFalse(hasattr(rtn, '__all__'))
        self.assertIn('RTN (Routing transport number', rtn.__doc__)
        self._raises_exact(lambda: rtn.validate('021000021', validate_check_digits=True), TypeError)
        # --- us siblings: ein/tin/atin accept, itin/ssn/ptin reject ---
        from stdnum.us import ein, tin, atin, itin, ssn, ptin
        for value in ('021000021', '026009593', '121000248', '112000025'):
            with self.subTest(value=value): self.assertEqual(ein.validate(value), value)
        self.assertEqual(ein.validate('02-1000021'), '021000021')
        self._raises_exact(lambda: ein.validate('11100002B'), InvalidFormat)
        self.assertEqual(ein.get_campus('021000021'), 'Brookhaven')
        self.assertEqual(ein.get_campus('121000248'), 'Andover')
        self.assertEqual(ein.get_campus('026009593'), 'Brookhaven')
        self.assertEqual(sorted(n for n in ('clean', 'compact', 'format', 'get_campus', 'is_valid', 'validate') if hasattr(ein, n)),
                         ['clean', 'compact', 'format', 'get_campus', 'is_valid', 'validate'])
        for mod in (tin, atin):
            with self.subTest(mod=mod): self.assertEqual(mod.validate('021000021'), '021000021')
        self._raises_exact(lambda: itin.validate('021000021'), InvalidComponent)
        self._raises_exact(lambda: ssn.validate('021000021'), InvalidComponent)
        self._raises_exact(lambda: ptin.validate('021000021'), InvalidFormat)
        self.assertEqual(itin.validate('900-70-0000'), '900700000')
        self.assertEqual(ssn.validate('123-45-6789'), '123456789')
        self.assertEqual(ptin.validate('P12345678'), 'P12345678')
        # --- us package shape ---
        import stdnum.us as us_pkg
        self.assertEqual(sorted(m.name for m in pkgutil.walk_packages(us_pkg.__path__)),
                         ['atin', 'ein', 'itin', 'ptin', 'rtn', 'ssn', 'tin'])
        init_lines = [l.strip() for l in Path(us_pkg.__file__).read_text().splitlines()
                      if (l.strip().startswith('import ') or l.strip().startswith('from ')) and '__future__' not in l]
        self.assertEqual(init_lines, [])
        self.assertIn('Collection of United States numbers.', us_pkg.__doc__)
        tin_src = Path(__import__('stdnum.us.tin', fromlist=['x']).__file__).read_text()
        self.assertIn('from stdnum.us import atin, ein, itin, ptin, ssn', tin_src)
        rtn_importers = [p for p in Path(stdnum.__file__).parent.rglob('*.py')
                         if 'rtn' in p.read_text(errors='ignore') and 'us/rtn.py' not in str(p)
                         and ('import rtn' in p.read_text(errors='ignore') or 'us.rtn' in p.read_text(errors='ignore'))]
        self.assertEqual(rtn_importers, [])
        # --- luhn / siren / regon partial acceptance ---
        from stdnum import luhn
        self.assertTrue(luhn.is_valid('021000021'))
        for value in ('026009593', '121000248', '111000025'):
            with self.subTest(value=value): self.assertFalse(luhn.is_valid(value))
        for value, expected in (('02100002', '1'), ('02600959', '7'), ('12100024', '4'), ('11100002', '2')):
            with self.subTest(value=value): self.assertEqual(luhn.calc_check_digit(value), expected)
        from stdnum.fr import siren
        self.assertEqual(siren.validate('021000021'), '021000021')
        self.assertEqual(siren.validate('000000000'), '000000000')
        for value in ('026009593', '121000248', '111000025', '123456789'):
            with self.subTest(value=value):
                self._raises_exact(lambda v=value: siren.validate(v), InvalidChecksum)
        self.assertFalse(hasattr(siren, 'calc_check_digit'))
        self.assertIs(siren.luhn, luhn)
        from stdnum.pl import regon
        for value in ('021000021', '026009593', '000000000'):
            with self.subTest(value=value): self.assertEqual(regon.validate(value), value)
        for value in ('121000248', '111000025', '123456789'):
            with self.subTest(value=value):
                self._raises_exact(lambda v=value: regon.validate(v), InvalidChecksum)
        for value, expected in (('02100002', '1'), ('02600959', '3'), ('12100024', '2'),
                                ('00000000', '0'), ('12345678', '5')):
            with self.subTest(value=value): self.assertEqual(regon.calc_check_digit(value), expected)
        # --- iban / bic / ean / isbn / isin rejections ---
        from stdnum import iban, bic, ean, isbn, isin
        for value in ('021000021', '026009593', '121000248'):
            with self.subTest(value=value):
                self._raises_exact(lambda v=value: iban.validate(v), InvalidChecksum)
                self._raises_exact(lambda v=value: bic.validate(v), InvalidLength)
                self._raises_exact(lambda v=value: ean.validate(v), InvalidLength)
                self._raises_exact(lambda v=value: isbn.validate(v), InvalidChecksum)
                self._raises_exact(lambda v=value: isin.validate(v), InvalidLength)
        for mod in (iban, bic, ean, isbn, isin):
            with self.subTest(mod=mod): self.assertFalse(mod.is_valid('021000021'))
        self.assertEqual(isbn.validate('978-0-306-40615-7'), '9780306406157')
        self.assertEqual(ean.validate('9780306406157'), '9780306406157')
        self.assertEqual(isin.validate('US0378331005'), 'US0378331005')
        self.assertTrue(hasattr(isin, 'from_natid'))
        # --- gb siblings ---
        from stdnum.gb import nhs, utr, vat as gb_vat, sedol, upn
        self.assertEqual(nhs.validate('9434765870'), '9434765870')
        for value in ('021000021', '026009593', '121000248'):
            with self.subTest(value=value):
                self._raises_exact(lambda v=value: nhs.validate(v), InvalidLength)
                self._raises_exact(lambda v=value: utr.validate(v), InvalidLength)
                self._raises_exact(lambda v=value: gb_vat.validate(v), InvalidChecksum)
        self.assertFalse(nhs.is_valid('021000021'))
        self.assertEqual(utr.validate('1955839661'), '1955839661')
        self.assertEqual(utr.calc_check_digit('195583966'), '4')
        self.assertFalse(utr.is_valid('021000021'))
        self.assertEqual(gb_vat.validate('GB980780684'), '980780684')
        self.assertTrue(gb_vat.is_valid('GB980780684'))
        self.assertFalse(gb_vat.is_valid('021000021'))
        self.assertEqual(gb_vat.checksum('980780684'), 0)
        self.assertEqual(gb_vat.format('980780684'), '980 7806 84')
        self.assertEqual(sedol.validate('0263494'), '0263494')
        self._raises_exact(lambda: sedol.validate('021000021'), InvalidLength)
        self.assertFalse(sedol.is_valid('021000021'))
        self.assertEqual(sedol.calc_check_digit('026349'), '4')
        self.assertEqual(sedol.to_isin('0263494'), 'GB0002634946')
        self.assertEqual(upn.calc_check_digit('A12345678901'), 'X')
        self._raises_exact(lambda: upn.validate('A123456789014'), InvalidComponent)
        self._raises_exact(lambda: upn.validate('021000021'), InvalidLength)
        self.assertFalse(upn.is_valid('021000021'))
        # --- es siblings ---
        from stdnum.es import dni, nie, nif, cif
        from stdnum.es import vat as es_vat
        self.assertEqual(dni.validate('12345678Z'), '12345678Z')
        for value in ('021000021', '026009593', '121000248'):
            with self.subTest(value=value):
                self._raises_exact(lambda v=value: dni.validate(v), InvalidChecksum)
                self._raises_exact(lambda v=value: nie.validate(v), InvalidFormat)
                self._raises_exact(lambda v=value: nif.validate(v), InvalidChecksum)
                self._raises_exact(lambda v=value: cif.validate(v), InvalidFormat)
        self.assertIs(es_vat, nif, 'es vat is nif as vat')
        from stdnum.es import cae, ccc, cups, iban as es_iban, postal_code, referenciacatastral
        for mod in (cae, ccc, cups, postal_code, referenciacatastral):
            for value in ('021000021', '026009593', '121000248'):
                with self.subTest(mod=mod, value=value):
                    self._raises_exact(lambda m=mod, v=value: m.validate(v), InvalidLength)
            self.assertFalse(mod.is_valid('021000021'))
        for value in ('021000021', '026009593', '121000248'):
            with self.subTest(value=value):
                self._raises_exact(lambda v=value: es_iban.validate(v), InvalidChecksum)
        self.assertFalse(es_iban.is_valid('021000021'))
        self.assertEqual(ccc.validate('21000418461234567890'), '21000418461234567890')
        self.assertEqual(ccc.calc_check_digits('21000418001234567890'), '46')
        self._raises_exact(lambda: ccc.validate('21000418441234567890'), InvalidChecksum)
        # --- other countries' nif modules ---
        from stdnum.pt import nif as pt_nif
        from stdnum.fr import nif as fr_nif
        from stdnum.dz import nif as dz_nif
        self.assertEqual(pt_nif.validate('123456789'), '123456789')
        self._raises_exact(lambda: pt_nif.validate('021000021'), InvalidFormat)
        self._raises_exact(lambda: pt_nif.validate('026009593'), InvalidFormat)
        self._raises_exact(lambda: pt_nif.validate('121000248'), InvalidChecksum)
        self.assertFalse(pt_nif.is_valid('021000021'))
        self.assertEqual(fr_nif.validate('3023217600053'), '3023217600053')
        for value in ('021000021', '026009593', '121000248'):
            with self.subTest(value=value):
                self._raises_exact(lambda v=value: fr_nif.validate(v), InvalidLength)
        self.assertFalse(fr_nif.is_valid('021000021'))
        self.assertEqual(dz_nif.validate('123456789012345'), '123456789012345')
        for value in ('021000021', '026009593', '121000248'):
            with self.subTest(value=value):
                self._raises_exact(lambda v=value: dz_nif.validate(v), InvalidLength)
        self.assertFalse(dz_nif.is_valid('021000021'))
        # --- personnummer / cpf / cnpj / pesel / codicefiscale / bsn / curp / rfc / ar.dni ---
        from stdnum.se import personnummer
        self.assertEqual(personnummer.validate('880320-0016'), '880320-0016')
        for value in ('021000021', '026009593', '121000248'):
            with self.subTest(value=value):
                self._raises_exact(lambda v=value: personnummer.validate(v), InvalidLength)
        self.assertFalse(personnummer.is_valid('021000021'))
        from stdnum.br import cpf, cnpj
        self.assertEqual(cpf.validate('11144477735'), '11144477735')
        self._raises_exact(lambda: cpf.validate('11144477736'), InvalidChecksum)
        self._raises_exact(lambda: cpf.validate('1114447773'), InvalidLength)
        for value in ('021000021', '026009593', '121000248'):
            with self.subTest(value=value):
                self._raises_exact(lambda v=value: cpf.validate(v), InvalidLength)
        self.assertFalse(cpf.is_valid('021000021'))
        self.assertEqual(cpf._calc_check_digits('111444777'), '35')
        self.assertFalse(hasattr(cpf, 'calc_check_digits'))
        self.assertEqual(cnpj.validate('11222333000181'), '11222333000181')
        for value in ('021000021', '026009593', '121000248'):
            with self.subTest(value=value):
                self._raises_exact(lambda v=value: cnpj.validate(v), InvalidLength)
        self.assertFalse(cnpj.is_valid('021000021'))
        self.assertEqual(cnpj.calc_check_digits('112223330001'), '81')
        from stdnum.pl import pesel
        self.assertEqual(pesel.validate('44051401359'), '44051401359')
        for value in ('021000021', '026009593', '121000248'):
            with self.subTest(value=value):
                self._raises_exact(lambda v=value: pesel.validate(v), InvalidLength)
        self.assertFalse(pesel.is_valid('021000021'))
        self.assertEqual(pesel.calc_check_digit('4405140135'), '9')
        self.assertEqual(str(pesel.get_birth_date('44051401359')), '1944-05-14')
        self.assertEqual(pesel.get_gender('44051401359'), 'M')
        from stdnum.it import codicefiscale
        self.assertEqual(codicefiscale.validate('RCCMNL83S18D969H'), 'RCCMNL83S18D969H')
        for value in ('021000021', '026009593', '121000248'):
            with self.subTest(value=value):
                self._raises_exact(lambda v=value: codicefiscale.validate(v), InvalidLength)
        self.assertFalse(codicefiscale.is_valid('021000021'))
        self.assertEqual(codicefiscale.calc_check_digit('RCCMNL83S18D969'), 'H')
        self.assertEqual(str(codicefiscale.get_birth_date('RCCMNL83S18D969H')), '1983-11-18')
        self.assertEqual(codicefiscale.get_gender('RCCMNL83S18D969H'), 'M')
        from stdnum.nl import bsn
        self.assertEqual(bsn.validate('111222333'), '111222333')
        for value in ('021000021', '026009593', '121000248'):
            with self.subTest(value=value):
                self._raises_exact(lambda v=value: bsn.validate(v), InvalidChecksum)
        self.assertFalse(bsn.is_valid('021000021'))
        self.assertEqual(bsn.checksum('111222333'), 0)
        from stdnum.mx import curp, rfc
        self.assertEqual(curp.validate('BOXW310820HNERXN09'), 'BOXW310820HNERXN09')
        for value in ('021000021', '026009593', '121000248'):
            with self.subTest(value=value):
                self._raises_exact(lambda v=value: curp.validate(v), InvalidLength)
        self.assertFalse(curp.is_valid('021000021'))
        self.assertEqual(curp.calc_check_digit('BOXW310820HNERXN0'), '9')
        self.assertEqual(str(curp.get_birth_date('BOXW310820HNERXN09')), '1931-08-20')
        self.assertEqual(curp.get_gender('BOXW310820HNERXN09'), 'M')
        self.assertEqual(rfc.validate('CUMP8007283D5'), 'CUMP8007283D5')
        for value in ('021000021', '026009593', '121000248'):
            with self.subTest(value=value):
                self._raises_exact(lambda v=value: rfc.validate(v), InvalidLength)
        self.assertFalse(rfc.is_valid('021000021'))
        self.assertEqual(rfc.calc_check_digit('CUMP8007283D'), '0')
        from stdnum.ar import dni as ar_dni
        for value in ('021000021', '026009593', '121000248'):
            with self.subTest(value=value):
                self._raises_exact(lambda v=value: ar_dni.validate(v), InvalidLength)
        self.assertFalse(ar_dni.is_valid('021000021'))
        self.assertEqual(ar_dni.validate('23651498'), '23651498')
        # --- orgnr / se.vat / postnummer / cpr / iva / mx.vat ---
        from stdnum.se import orgnr
        from stdnum.se import vat as se_vat
        from stdnum.se import postnummer
        from stdnum.dk import cpr
        from stdnum.it import iva
        from stdnum.mx import vat as mx_vat
        for value in ('021000021', '026009593', '121000248'):
            with self.subTest(value=value):
                self._raises_exact(lambda v=value: orgnr.validate(v), InvalidLength)
                self._raises_exact(lambda v=value: cpr.validate(v), InvalidLength)
                self._raises_exact(lambda v=value: iva.validate(v), InvalidLength)
                self._raises_exact(lambda v=value: mx_vat.validate(v), InvalidLength)
                self._raises_exact(lambda v=value: se_vat.validate(v), InvalidFormat)
        self._raises_exact(lambda: postnummer.validate('021000021'), InvalidFormat)
        self._raises_exact(lambda: postnummer.validate('026009593'), InvalidFormat)
        self._raises_exact(lambda: postnummer.validate('121000248'), InvalidLength)
        for mod in (orgnr, se_vat, postnummer, cpr, iva, mx_vat):
            with self.subTest(mod=mod): self.assertFalse(mod.is_valid('021000021'))
        self.assertIs(mx_vat, rfc)
        self.assertIsNot(se_vat, orgnr)
        self.assertEqual(orgnr.validate('5560125790'), '5560125790')
        # --- fresh-interpreter stdnum import forms ---
        def fresh(code):
            return subprocess.run([sys.executable, '-c', code], capture_output=True, text=True)
        self.assertEqual(fresh('import stdnum\nassert not hasattr(stdnum, "us")').returncode, 0)
        self.assertEqual(fresh('import stdnum.us\nassert not hasattr(stdnum.us, "rtn")').returncode, 0)
        self.assertEqual(fresh('from stdnum import us\nassert not hasattr(us, "rtn")').returncode, 0)
        self.assertEqual(fresh('import stdnum.us.rtn\nassert stdnum.us.rtn.validate("021000021") == "021000021"').returncode, 0)
        self.assertEqual(fresh('from stdnum.us import rtn\nassert rtn.validate("021000021") == "021000021"').returncode, 0)
        self.assertEqual(fresh('from stdnum.us.rtn import validate\nassert validate("021000021") == "021000021"').returncode, 0)
        self.assertEqual(fresh('import stdnum.us.rtn as r\nassert r.validate("021000021") == "021000021"').returncode, 0)
        self.assertEqual(fresh('from stdnum.us import rtn as r\nassert r.validate("021000021") == "021000021"').returncode, 0)
        self.assertEqual(fresh('import stdnum.es\nassert stdnum.es.vat is stdnum.es.nif').returncode, 0)
        self.assertEqual(fresh('from stdnum.mx import vat, rfc\nassert vat is rfc').returncode, 0)
        for code in ('import stdnum.es.vat', 'import stdnum.mx.vat'):
            result = fresh(code)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('ModuleNotFoundError', result.stderr)
        for code in ('import stdnum.us\nstdnum.us.rtn.validate("021000021")',
                     'from stdnum import us\nus.rtn.validate("021000021")',
                     'import stdnum\nstdnum.us.rtn.validate("021000021")'):
            result = fresh(code)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('AttributeError', result.stderr)

    def test_generic_and_live(self):
        for name in GENERIC_NAMES:
            with self.subTest(name=name):
                self.assertTrue(evidence('obj.' + name + '(x)'))
                self.assertTrue(evidence('from lib import ' + name + ' as f\nf(x)'))
                self.assertTrue(evidence('from lib import ' + name + '\n' + name + '(x)'))
                self.assertTrue(evidence('from lib import ' + name + ' as f\nx = f(y)'))
                self.assertFalse(evidence(name + '(x)'))
                self.assertFalse(evidence('def ' + name + '(x): pass\n' + name + '(x)'))
        validators = self._live('validators')
        for name in ('aba', 'routing', 'bank', 'rtn', 'swift', 'luhn', 'bic'):
            self.assertFalse(hasattr(validators, name))
        self.assertEqual(sorted(n for n in dir(validators) if not n.startswith('_')), list(VALIDATORS_PUBLIC_NAMES))
        self.assertEqual(len([n for n in dir(validators) if n.startswith('es_')]), 4)
        for name in ('base16', 'between', 'card_number', 'cusip', 'hostname', 'length', 'slug'):
            with self.subTest(name=name):
                self.assertIs(getattr(validators, name)('021000021'), True)
        for name in ('card_number', 'cusip'):
            for value in ('026009593', '121000248', '111000025'):
                with self.subTest(name=name, value=value):
                    self.assertIsInstance(getattr(validators, name)(value), validators.ValidationError)
        for name in ('es_nie', 'es_nif', 'es_cif', 'es_doi', 'isin', 'iban'):
            for value in ('021000021', '026009593', '121000248'):
                with self.subTest(name=name, value=value):
                    self.assertIsInstance(getattr(validators, name)(value), validators.ValidationError)
        self.assertIsInstance(validators.iban('US021000021'), validators.ValidationError)
        self.assertEqual(validators.es_nie.__module__, 'validators.i18n.es')
        self.assertEqual(validators.es_nif.__module__, 'validators.i18n.es')
        self.assertEqual(validators.es_cif.__module__, 'validators.i18n.es')
        self.assertEqual(validators.es_nie.__doc__.count('DOI string'), 3)
        self.assertEqual(validators.es_nif.__doc__.count('DOI string'), 3)
        self.assertIs(validators.es_nie('X1234567L'), True)
        self.assertIsInstance(validators.es_nie('12345678Z'), validators.ValidationError)
        self.assertIs(validators.es_nif('12345678Z'), True)
        self.assertIsInstance(validators.es_nif('X1234567L'), validators.ValidationError)
        self.assertIs(validators.es_doi('X1234567L'), True)
        self.assertIs(validators.es_doi('12345678Z'), True)
        idutils = self._live('idutils')
        for name in ('is_rtn', 'is_routing', 'is_aba', 'is_bank'):
            self.assertFalse(hasattr(idutils, name))
        self.assertFalse(hasattr(idutils, 'IDENTIFIERS'))
        self.assertEqual(len([n for n in dir(idutils) if n.startswith('is_')]), 48)
        for value, expected in (('021000021', ['ror', 'pmid']), ('021000022', ['ror', 'pmid']),
                                ('026009593', ['ror', 'pmid']), ('000000000', ['ror', 'pmid']),
                                ('123456789', ['gnd', 'pmid']), ('121000248', ['gnd', 'pmid']),
                                ('111000025', ['gnd', 'pmid']), ('999999999', ['pmid']),
                                ('900000000', ['pmid']), ('021 000 021', []), ('02100002', ['issn', 'pmid']),
                                ('12345678', ['pmid']), ('9434765870', ['isbn'])):
            with self.subTest(value=value):
                self.assertEqual(idutils.detect_identifier_schemes(value), expected)
        self.assertEqual(idutils.is_pmid('021000021').group(), '021000021')
        self.assertEqual(idutils.is_ror('021000021').group(), '021000021')
        self.assertIsNone(idutils.is_ror('123456789'))
        self.assertIsNone(idutils.is_gnd('021000021'))
        self.assertEqual(idutils.is_gnd('123456789').group(), '123456789')
        self.assertIsNone(idutils.is_gnd('999999999'))
        self.assertIs(idutils.is_viaf('021000021'), False)
        self.assertIs(idutils.is_viaf('123456789'), True)
        self.assertIs(idutils.is_isbn('021000021'), False)
        self.assertIs(idutils.is_isbn10('021000021'), False)
        self.assertIsNone(idutils.is_handle('021000021'))
        self.assertIs(idutils.is_rfc3987_iri('021000021'), False)
        self.assertIs(idutils.is_rfc3987_ipath_absolute('021000021'), False)
        self.assertIs(idutils.is_issn('02100002'), True)
        self.assertIs(idutils.is_issn('021000021'), False)
        self.assertIs(idutils.is_isbn10('0-306-40615-2'), True)
        self.assertIs(idutils.is_isbn('978-0-306-40615-7'), True)
        self.assertEqual(idutils.detect_identifier_schemes('978-0-306-40615-7'), ['isbn'])
        self.assertEqual(idutils.normalize_pid('021000021', 'rtn'), '021000021')
        self.assertEqual(idutils.to_url('021000021', 'rtn'), '')

    def test_not_evidence(self):
        for module in SIBLING_MODULES:
            for method in (('compact', 'clean', 'calc_check_digit') if module == 'stdnum.us.rtn' else ('validate', 'is_valid')):
                with self.subTest(module=module, method=method):
                    self.assertFalse(evidence('import ' + module + ' as m\nm.' + method + '(x)'))
        for code in ('from stdnum.us.rtn import compact\ncompact(x)',
                     'from stdnum.us.rtn import clean\nclean(x)',
                     'from stdnum.us.rtn import calc_check_digit\ncalc_check_digit(x)',
                     'from stdnum.us.rtn import format\nformat(x)',
                     'from stdnum.us.rtn import checksum\nchecksum(x)',
                     'from stdnum.us.rtn import get_bank\nget_bank(x)',
                     'from stdnum.us.rtn import get_institution\nget_institution(x)',
                     'from stdnum.us.rtn import regexp\nregexp(x)',
                     'import validators\nvalidators.es_nie(x)'):
            with self.subTest(code=code): self.assertFalse(evidence(code))
        for name in ('iban', 'es_nie', 'es_nif', 'es_cif', 'es_doi', 'isin', 'base16', 'between', 'card_number', 'cusip', 'hostname', 'length', 'slug'):
            self.assertFalse(evidence('import validators\nvalidators.' + name + '(x)'))
        for code in ('from validators import es_nie as check\ncheck(x)',
                     'from validators import es_nie\nes_nie(x)',
                     'import validators as v\nv.es_nie(x)',
                     'from validators import es_doi\nes_doi(x)',
                     'from validators import es_doi as e\ne(x)',
                     'import validators as v\nv.es_doi(x)',
                     'import stdnum.es.vat\nstdnum.es.vat.validate(x)',
                     'import stdnum.mx.vat\nstdnum.mx.vat.validate(x)',
                     'from stdnum.mx import vat\nvat.validate(x)',
                     'from stdnum.es import vat\nvat.validate(x)',
                     'from stdnum.es import nif\nnif.validate(x)'):
            with self.subTest(code=code): self.assertFalse(evidence(code))
        for code in NOT_EVIDENCE_SNIPPETS:
            with self.subTest(code=code): self.assertFalse(evidence(code))

    def test_cli(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'docs').mkdir()
            (root / 'docs' / 'x.md').write_text('validate routing number')
            with contextlib.redirect_stdout(io.StringIO()) as out:
                self.assertEqual(main(['audit', tmp, '--json']), 2)
                data = json.loads(out.getvalue())
                self.assertEqual(len(data['findings']), 1)
                self.assertEqual(data['findings'][0]['id'], 'documented-routing-number-validation-claim-false')
                self.assertEqual(data['findings'][0]['severity'], 'HIGH')
                self.assertEqual(data['findings'][0]['message'], 'No production evidence found.')
                self.assertIn('production_evidence', data)
                self.assertFalse(data['production_evidence'])
            with contextlib.redirect_stdout(io.StringIO()) as out:
                self.assertEqual(main(['audit', tmp, '--verbose']), 2)
                self.assertIn('Documents: ', out.getvalue())
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(main(['audit', tmp, '--ignore', 'docs']), 0)
            # Test-only evidence: MEDIUM, exit 0 under --fail-on high, 2 under medium.
            (root / 'tests').mkdir()
            (root / 'tests' / 'test_x.py').write_text('from stdnum.us.rtn import validate\nvalidate(x)')
            with contextlib.redirect_stdout(io.StringIO()) as out:
                self.assertEqual(main(['audit', tmp, '--json']), 0)
                data = json.loads(out.getvalue())
                self.assertEqual(data['findings'][0]['severity'], 'MEDIUM')
                self.assertEqual(data['findings'][0]['message'], 'Evidence occurs only in tests.')
                self.assertTrue(data['test_evidence'])
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(main(['audit', tmp, '--fail-on', 'medium']), 2)
            # Split module: import in one file, call in another, is NOT evidence.
            (root / 'tests' / 'test_x.py').unlink()
            (root / 'a.py').write_text('from stdnum.us.rtn import validate')
            (root / 'b.py').write_text('validate(x)')
            with contextlib.redirect_stdout(io.StringIO()) as out:
                self.assertEqual(main(['audit', tmp, '--json']), 2)
                data = json.loads(out.getvalue())
                self.assertEqual(data['findings'][0]['severity'], 'HIGH')
                self.assertFalse(data['production_evidence'])
            # Denial: negative claim in docs + production evidence contradicts it.
            (root / 'a.py').write_text('from stdnum.us.rtn import validate\nvalidate(x)')
            (root / 'b.py').unlink()
            (root / 'docs' / 'x.md').write_text('no routing number validation')
            with contextlib.redirect_stdout(io.StringIO()) as out:
                self.assertEqual(main(['audit', tmp, '--json']), 2)
                data = json.loads(out.getvalue())
                self.assertEqual(data['findings'][0]['id'], 'documented-no-routing-number-validation-claim-false')
                self.assertEqual(data['findings'][0]['severity'], 'HIGH')
                self.assertTrue(data['production_evidence'])
            # Root README.md counts as a document.
            (root / 'docs' / 'x.md').unlink()
            (root / 'a.py').unlink()
            (root / 'README.md').write_text('validate routing number')
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(main(['audit', tmp, '--json']), 2)
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(main(['audit', tmp, '--ignore', 'README.md']), 0)
            with contextlib.redirect_stdout(io.StringIO()):
                with self.assertRaises(SystemExit) as ex:
                    main(['--version'])
                self.assertEqual(ex.exception.code, 0)
            with contextlib.redirect_stdout(io.StringIO()):
                with self.assertRaises(SystemExit) as ex:
                    main(['--help'])
                self.assertEqual(ex.exception.code, 0)
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(main(['audit', str(root / 'nope')]), 1)
        # Self-audit of this project: README prose is clean, evidence is test-only.
        project = Path(__file__).resolve().parents[1]
        if not (project / 'README.md').exists():
            self.skipTest('project root not importable')
        with contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(main(['audit', str(project)]), 0)
            self.assertIn('PASS', out.getvalue())
