# US bank routing number claim audit

This offline tool audits documented US bank routing number claims against static Python source evidence. It does not determine whether a bank exists or uses a number.

Install and run:

```
python3 -m pip install .
routing-number-validation-claim-audit audit .
python3 -m routing_number_validation_claim_audit audit . --json
```

The audit reads root README and Markdown under docs, excluding fenced blocks. It scans Python syntax without executing it. Production and test evidence are distinguished. Use `--fail-on medium`, `--verbose`, and repeat `--ignore PREFIX` as needed. Exit status is 0 for pass, 2 for threshold findings, and 1 for usage or I/O errors.

Finding identifiers:

```
documented-routing-number-validation-claim-false
documented-no-routing-number-validation-claim-false
```

## Matched phrases

```
validate routing number
validates routing number
validating routing number
routing number validation
routing number validations
routing number validator
routing number validation check
routing number check
check routing number
checks routing number
checking routing number
routing number checker
verify routing number
verifies routing number
verifying routing number
routing number verification
routing number is valid
routing number is invalid
valid routing number
invalid routing number
routing number validity
routing number format validation
validate routing number format
routing number length validation
routing number character validation
is valid routing number
is routing number valid
routing number validation library
routing number validation function
routing number validation tool
routing number check digit validation
validate routing number check digit
routing number checksum validation
routing number digit validation
validate aba routing number
aba routing number validation
aba routing number validator
validate aba number
aba number validation
aba number validator
validate rtn
rtn validation
rtn validator
validate routing transit number
routing transit number validation
routing transit number validator
routing number format check
check routing number format
routing number check digit check
routing number validation service
no routing number validation
does not validate routing number
no routing number validator
no routing number validation check
does not support routing number validation
without routing number validation
routing number validation not supported
routing number validation not available
cannot validate routing number
cannot check routing number
does not check routing number
no routing number check
does not verify routing number
no routing number verification
routing number validation not implemented
does not validate routing number format
does not check routing number format
no aba routing number validation
does not validate aba routing number
no rtn validation
does not validate rtn
no routing transit number validation
does not validate routing transit number
cannot validate routing number format
```

## Differentiation

- checking whether input is checked at all (the generic validation family)
- checking whether a bank account number passes the IBAN check digit (the IBAN-validation family)
- checking whether a version string is a well-formed semantic version (the semver-validation family)
- checking whether a hardware address string is well-formed (the MAC-address-validation family)
- checking whether a business identifier code string is well-formed (the BIC-validation family)
- checking whether a cron-expression string is well-formed (the cron-expression-validation family)
- turning a cron-expression string into a human-readable sentence (the cron-expression-description family)
- checking whether anything runs on a schedule (the scheduled-execution family)
- checking whether a date string is well-formed (the date-validation family)
- checking whether a call times out (the timeout family)
- checking whether a payment is processed (the payment-processing family)
- reading a card number out of a document (the credit-card-extraction family)
- checking whether a user is authenticated (the auth family)
- hashing a password (the password-hashing family)
- generating a password (the password-generation family)
- encrypting a PDF (the PDF-encryption family)
- sending an email (the email-sending family)
- sending a text message (the SMS-sending family)
- reading data out of a document (the document-extraction family)
- scanning a barcode (the barcode-scanning family)
- checking whether a password is strong (the password-strength family)
- checking whether a document matches a JSON Schema (the JSON-Schema-validation family)
- checking whether a card number is a well-formed, Luhn-valid number of a recognised card brand (the credit-card-validation family)
- checking whether a domain name is well-formed (the domain-validation family)
- checking whether a web address is well-formed (the URL-validation family)
- checking whether an IP address is well-formed (the IP-validation family)
- parsing JSON (the JSON-parsing family)
- matching a regular expression (the regex family)
- parsing a URL (the URL-parsing family)
- fetching a URL (the URL-fetching family)
- resolving a domain name (the DNS family)
- generating a barcode (the barcode-generation family)
- reading an account number out of a document (the account-extraction family)
- reading a vehicle identification number out of a document (the VIN-extraction family)
- decoding a vehicle identification number (the VIN-decoding family)
- looking up a vehicle identification number's history (the VIN-history-lookup family)
- checking whether a hex color string is well-formed (the hex-color-validation family)
- checking whether a chemical registry number string is well-formed (the CASRN-validation family)
- checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and judging one says nothing about a 9-digit US bank number)
- checking whether a securities identifier string is well-formed (the ISIN-validation family — an ISIN is a 12-character identifier with a two-letter country code, and judging one says nothing about a 9-digit US bank number)
- looking up a securities identifier's record (the ISIN-record-query family)
- reading a securities identifier out of a document (the ISIN-extraction family)
- checking whether a security identifier string is well-formed (the SEDOL-validation family — a SEDOL is a 7-character UK identifier with a weighted check digit, and judging one says nothing about a 9-digit US bank number)
- checking whether a device identifier string is well-formed (the IMEI-validation family)
- checking whether a mobile equipment identifier string is well-formed (the MEID-validation family)
- checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family)
- checking whether a music number string is well-formed (the ISMN-validation family)
- checking whether an audiovisual number string is well-formed (the ISAN-validation family)
- checking whether a release identifier string is well-formed (the GRid-validation family)
- checking whether a serial number string is well-formed (the generic-serial-number family)
- checking whether a financial instrument identifier string is well-formed (the FIGI-validation family)
- looking up a financial instrument identifier's record (the FIGI-record-query family)
- reading a financial instrument identifier out of a document (the FIGI-extraction family)
- checking whether a recording code string is well-formed (the ISRC-validation family)
- checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family)
- checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family)
- checking whether a Tron address string is well-formed (the Tron-address-validation family)
- checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family)
- checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family)
- checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family)
- checking whether a transaction hash string is well-formed (the transaction-hash-validation family)
- checking whether a private key string is well-formed (the private-key-validation family)
- looking up a balance or transactions on a block explorer (the block-explorer family)
- generating an address (the address-generation family)
- reading an address out of a document (the address-extraction family)
- confirming receipt of a payment (the payment-receipt family)
- reading a spreadsheet (the spreadsheet-reading family)
- generating a spreadsheet (the spreadsheet-generation family)
- reading a Word document (the Word-reading family)
- generating a Word document (the Word-generation family)
- reading a presentation (the presentation-reading family)
- generating a presentation (the presentation-generation family)
- extracting text from a PDF (the PDF-extraction family)
- generating a PDF (the PDF-generation family)
- merging PDFs (the PDF-merging family)
- splitting a PDF (the PDF-splitting family)
- rotating a PDF (the PDF-rotation family)
- filling a PDF form (the PDF-form-filling family)
- watermarking a PDF (the PDF-watermarking family)
- redacting a PDF (the PDF-redaction family)
- compressing a PDF (the PDF-compression family)
- annotating a PDF (the PDF-annotation family)
- checking whether a container number string is well-formed (the container-number-validation family)
- checking whether a ship number string is well-formed (the IMO-validation family)
- checking whether a subscriber identity string is well-formed (the IMSI-validation family)
- checking whether a tax identifier string is well-formed (the VATIN-validation family)
- checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family)
- checking whether a classification string is well-formed (the classification-validation family)
- checking whether a six-character classification string is well-formed (the CFI-validation family)
- checking whether a string is a well-formed digital object identifier string (the doi family)
- checking whether a string is a well-formed handle-system string (the handle family)
- checking whether a string is a well-formed archival resource key (the ark family)
- checking whether a string is a well-formed preprint identifier string (the arxiv family)
- checking whether a string is a well-formed bare decimal integer string (the pmid family — is_pmid matches any all-digit string, so it returns a Match for every 9-digit US bank string — but a Match is not a validity judgement)
- checking whether a string is a well-formed PubMed Central ID string (the pmcid family)
- checking whether a string is a well-formed researcher identifier string (the orcid family)
- checking whether a serial number passes the ISSN check digit (the issn family)
- checking whether a book number passes the ISBN-10 / ISBN-13 check digit (the isbn family — is_isbn and is_isbn10 return False for every 9-digit US bank string, because a 9-digit string is not an ISBN-10 — unlike the UK family, where every valid number is also a valid ISBN-10)
- checking whether a URL is well-formed (the url family)
- checking whether a string is a well-formed ror string (the ror family — is_ror returns a Match for every 0-leading 9-digit string, so a bare ROR call accepts a 9-digit US bank string without judging anything about it)
- checking whether a string is a well-formed virtual authority file identifier string (the viaf family — is_viaf returns True for non-zero-leading 9-digit strings such as '123456789', so a bare VIAF call accepts a digit-only string without judging anything about it — but it returns False for 0-leading 9-digit strings such as '021000021')
- checking whether a string is a well-formed wikidata identifier string (the wikidata family)
- checking whether a string is a well-formed integrated authority file identifier string (the gnd family — is_gnd returns a Match for some non-zero-leading 9-digit strings such as '123456789' and None for 0-leading ones, so a bare GND call never judges a 9-digit US bank string)
- checking whether a string is a well-formed software-heritage string (the swh family)
- checking whether a string is a well-formed openalex identifier string (the openalex family)
- checking whether a string is a well-formed name identifier string (the isni family)
- checking whether a library identifier string is well-formed (the isil family)
- checking whether a string is a well-formed text-content string (the istc family)
- checking whether a string is a well-formed science-resource string (the cstr family)
- checking whether a string is a well-formed research-resource string (the rrid family)
- checking whether a string is a well-formed uniform resource name string (the urn family)
- checking whether a string is a well-formed life science identifier string (the lsid family)
- checking whether a string is a well-formed ads bibliographic code string (the ads family)
- checking whether a string is a well-formed ascl identifier string (the ascl family)
- checking whether a string is a well-formed sha-1 digest string (the sha1 family)
- checking whether a string is a well-formed persistent uniform resource locator string (the purl family)
- checking whether a barcode number string is well-formed (the ean family)
- checking whether a barcode number string is well-formed (the gtin family)
- checking whether a card number is well-formed (the credit-card family)
- checking whether an email address is well-formed (the email family)
- checking whether a phone number is well-formed (the phone family)
- checking whether a universally unique identifier string is well-formed (the uuid family)
- checking whether an 11-digit Italian VAT number string is well-formed (the IVA-validation family — a Partita IVA is an 11-digit Italian VAT number with a Luhn check digit and a province code, and judging one says nothing about a 9-digit US bank number)
- checking whether a creditor-reference string is well-formed (the creditor-reference family)
- reading a classification string out of a document (the classification-code-extraction family)
- looking a string up by its classification code (the classification-code-lookup family)
- assigning a new classification code to a string (the classification-code-assignment family)
- checking whether a string is a well-formed hal identifier string (the hal family)
- checking whether a currency code string is well-formed (the currency-code-validation family)
- checking whether a string is a well-formed UniProt accession string (the uniprot family)
- checking whether a string passes the Luhn check digit on its own (the Luhn-algorithm family — Luhn is an algorithm, not an identifier judgement, and any digit string of any length can pass it; the US bank number check is a 3-7-1 weighted mod-10 check digit, not a Luhn digit — but a bare Luhn call HAPPENS to accept '021000021', because the Luhn check digit for '02100002' is also '1', so a Luhn pass says nothing about a 9-digit US bank string — luhn.validate('026009593') raises InvalidChecksum)
- checking whether a 14-digit French company identifier string is well-formed (the SIRET-validation family — a SIRET is a 14-digit identifier whose first 9 digits are a French company number, and judging one says nothing about a 9-digit US bank number; vetoed in R321 as a thin duplicate of SIREN)
- checking whether a French VAT number string is well-formed (the French-VAT-validation family — a French VAT number is an 11-digit number computed from a French company number, and judging one says nothing about a 9-digit US bank number)
- checking whether a French business identifier string is well-formed (the other-French-business-identifiers family — RCS numbers and other French registry identifiers are different identifiers from a 9-digit US bank number)
- checking whether a six-character German securities identifier string is well-formed (the WKN-validation family — a WKN is a 6-character identifier with no check digit, and judging one says nothing about a 9-digit US bank number)
- checking whether a legal entity identifier string is well-formed (the LEI-validation family)
- checking whether a 9-digit French company identifier string is well-formed (the SIREN-validation family — a SIREN is a 9-digit identifier with a Luhn check digit, and judging one says nothing about a 9-digit US bank number)
- checking whether a 9-digit Dutch citizen number string is well-formed (the BSN-validation family — a BSN is a 9-digit identifier judged by the elfproef, and judging one says nothing about a 9-digit US bank number; covered in R326)
- checking whether an 11-digit Brazilian personal identifier string is well-formed (the CPF-validation family — a CPF is an 11-digit identifier with two check digits computed by a mod-11 weighted algorithm, and judging one says nothing about a 9-digit US bank number; covered in R322)
- checking whether an 11-digit Polish personal identifier string is well-formed (the PESEL-validation family — a PESEL is an 11-digit Polish personal number with a birth-date code and one check digit, and judging one says nothing about a 9-digit US bank number; covered in R324)
- checking whether an Italian personal tax code string is well-formed (the codice-fiscale-validation family — a Codice Fiscale is a 16-character alphanumeric code with a month letter, a gendered day code, a place code, and one check character, and judging one says nothing about a 9-digit US bank number; covered in R325)
- checking whether a 10-digit Polish tax identifier string is well-formed (the NIP-validation family — a NIP is a 10-digit Polish tax number with a weighted checksum, and judging one says nothing about a 9-digit US bank number)
- checking whether a 9- or 14-digit Polish business register number string is well-formed (the REGON-validation family — a REGON is a 9- or 14-digit Polish statistical identifier with its own check digits, and judging one says nothing about a 9-digit US bank number — the library accepts '021000021' and '026009593' as REGONs, because their REGON check digits coincide with the US bank check digits)
- checking whether a 14-character Brazilian company identifier string is well-formed (the CNPJ-validation family — a CNPJ is a 14-character identifier with two check digits computed by a mod-11 weighted algorithm, and judging one says nothing about a 9-digit US bank number; covered in R323)
- checking whether a Dutch VAT number string is well-formed (the BTW-validation family — a BTW number is a Dutch VAT number built from a Dutch personal number or company number plus the letter B and two digits, and judging one says nothing about a 9-digit US bank number)
- checking whether a Dutch education number string is well-formed (the onderwijsnummer-validation family — an onderwijsnummer is a Dutch education number for students without a Dutch personal number, using a checksum mechanism similar to the Dutch one, and judging one says nothing about a 9-digit US bank number)
- checking whether a 10-digit Swedish company number string is well-formed (the orgnr-validation family — an orgnr is a 10-digit Swedish company number judged by Luhn only, with no letter at all, and judging one says nothing about a 9-digit US bank number)
- checking whether a Swedish VAT number string is well-formed (the Swedish-VAT-validation family — a Swedish VAT number is a 12-digit number built from an orgnr plus the digits 01, and judging one says nothing about a 9-digit US bank number)
- checking whether a Swedish postal code string is well-formed (the postnummer-validation family — a Swedish postal code is five digits with a space, and judging one says nothing about a 9-digit US bank number)
- checking whether a Danish citizen number string is well-formed (the CPR-validation family — a CPR is the Danish citizen number, also called "personnummer" in Danish, reading its date day-first with no checksum leg and a future-date rejection, and judging one says nothing about a 9-digit US bank number)
- checking whether a Swedish coordination number string is well-formed (the samordningsnummer-validation family — a coordination number is a Swedish identifier for people without a Swedish personal number, with the day of birth plus 60, and judging one says nothing about a 9-digit US bank number)
- checking whether a 10- or 12-digit Swedish personal identity number string is well-formed (the personnummer-validation family — a personnummer is a 10- or 12-digit Swedish number with a birth date and a Luhn check digit, and judging one says nothing about a 9-digit US bank number; covered in R327)
- checking whether a 9-character Spanish tax identifier string is well-formed (the NIF-validation family — a NIF is a 9-character Spanish tax identifier covering personal numbers, foreigner numbers, and company numbers, and judging one says nothing about a 9-digit US bank number as such — the NIF route calls the personal-number route internally for digit-leading numbers, but a lone NIF call judges a tax identifier, never a US bank number)
- checking whether a 9-character Spanish company tax number string is well-formed (the CIF-validation family — a CIF is a 9-character identifier starting with a letter, and judging one says nothing about a 9-digit US bank number — the library rejects every US-bank-shaped string as a CIF)
- checking whether a Spanish VAT number string is well-formed (the Spanish-VAT-validation family — a Spanish VAT number IS a NIF with an optional ES prefix, and judging one says nothing about a 9-digit US bank number as such — the VAT module is the NIF module, so a lone VAT call judges a VAT number, never a US bank number)
- checking whether a Spanish postal code string is well-formed (the Spanish-postal-code-validation family — a Spanish postal code is five digits, and judging one says nothing about a 9-digit US bank number)
- checking whether a Spanish bank account number string is well-formed (the CCC-validation family — a CCC is a 20-digit Spanish bank account number, and judging one says nothing about a 9-digit US bank number)
- checking whether a Spanish energy supply-point code string is well-formed (the CUPS-validation family — a CUPS is a 20–22 character code, and judging one says nothing about a 9-digit US bank number)
- checking whether a Spanish IBAN string is well-formed (the Spanish-IBAN-validation family — a Spanish IBAN is ES plus 22 digits, and judging one says nothing about a 9-digit US bank number)
- checking whether a Spanish cadastral reference string is well-formed (the referencia-catastral-validation family — a referencia catastral is a 20-character property code, and judging one says nothing about a 9-digit US bank number)
- checking whether a Spanish administrative activity code string is well-formed (the CAE-validation family — a CAE is a Spanish activity code, and judging one says nothing about a 9-digit US bank number)
- checking whether a 7–8 digit Argentine personal identity number string is well-formed (the Argentine-DNI family — an Argentine DNI is 7–8 digits with no letter at all, and judging one says nothing about a 9-digit US bank number — the two share only the personal-identifier idea)
- checking whether a 9-digit Portuguese tax identifier string is well-formed (the Portuguese-NIF-validation family — a Portuguese NIF is 9 digits, and judging one says nothing about a 9-digit US bank number)
- checking whether a French tax identifier string is well-formed (the French-NIF-validation family — a French NIF is a different identifier from a 9-digit US bank number)
- checking whether an Algerian tax identifier string is well-formed (the Algerian-NIF-validation family — an Algerian NIF is a different identifier from a 9-digit US bank number)
- checking whether a Spanish personal identity document number string is well-formed (the DNI-validation family — a DNI is an 8-digit-plus-letter Spanish personal number with a mod-23 check letter, and judging one says nothing about a 9-digit US bank number; covered in R328)
- checking whether a 12- or 13-character Mexican tax number string is well-formed (the RFC-validation family — an RFC is a 12- or 13-character Mexican tax number with a name-derived prefix and a birth-date or incorporation date, and judging one says nothing about a 9-digit US bank number — the library rejects every US-bank-shaped string as an RFC)
- checking whether a Mexican VAT number string is well-formed (the Mexican-VAT-validation family — a Mexican VAT number IS an RFC, and judging one says nothing about a 9-digit US bank number as such — the VAT module is the RFC module, so a lone VAT call judges a VAT number, never a US bank number)
- checking whether a 10-digit UK patient number string is well-formed (the NHS-validation family — an NHS number is a 10-digit UK patient identifier with a mod-11 check digit, and judging one says nothing about a 9-digit US bank number; covered in R330)
- checking whether a 13-character English pupil number string is well-formed (the UPN-validation family — a UPN is a 13-character English pupil number, and judging one says nothing about a 9-digit US bank number — the library rejects every US-bank-shaped string as a UPN with InvalidLength)
- checking whether a UK postcode string is well-formed (the UK-postcode-validation family — a UK postcode is an outward code plus an inward code with a space, and judging one says nothing about a 9-digit US bank number)
- checking whether a UK National Insurance number string is well-formed (the National-Insurance-number-validation family — a National Insurance number is two letters, six digits, and a letter, and judging one says nothing about a 9-digit US bank number)
- checking whether a UK driving licence number string is well-formed (the UK-driving-licence-validation family — a UK driving licence number is 18 characters mixing letters and digits, and judging one says nothing about a 9-digit US bank number)
- checking whether a UK sort code string is well-formed (the UK-sort-code-validation family — a UK sort code is six digits in three pairs, and judging one says nothing about a 9-digit US bank number)
- checking whether a 10-digit Scottish health index string is well-formed (the CHI-validation family — a CHI number is a 10-digit Scottish health identifier, and judging one says nothing about a 9-digit US bank number)
- checking whether a 10-digit Northern Ireland health and care number string is well-formed (the HCN-validation family — a Health and Care Number is a 10-digit Northern Ireland health identifier, and judging one says nothing about a 9-digit US bank number)
- checking whether a 9-digit US employer number string is well-formed (the EIN-validation family — an EIN is a 9-digit US employer number with NO check digit, and judging one says nothing about a 9-digit US bank number — the library accepts every 9-digit US bank string that passes the check digit as an EIN, because '02' is a valid campus prefix and there is no checksum leg)
- checking whether a 9-digit US individual tax number string is well-formed (the ITIN-validation family — an ITIN is a 9-digit US tax number starting with 9, and judging one says nothing about a 9-digit US bank number — the library rejects every 9-digit US bank string as an ITIN with InvalidComponent)
- checking whether a 9-digit US Social Security number string is well-formed (the SSN-validation family — an SSN is a 9-digit US number with area, group, and serial component rules and no check digit, and judging one says nothing about a 9-digit US bank number — the library rejects every 9-digit US bank string as an SSN with InvalidComponent)
- checking whether a 9-character US preparer tax number string is well-formed (the PTIN-validation family — a PTIN is a P plus 8 digits, and judging one says nothing about a 9-digit US bank number — the library rejects every 9-digit US bank string as a PTIN with InvalidFormat)
- checking whether a 9-digit US taxpayer number string is well-formed (the TIN-validation family — a TIN is a 9-digit US taxpayer number covering Social Security numbers, ITINs, EINs, PTINs, and ATINs, and judging one says nothing about a 9-digit US bank number as such — the TIN route accepts 9-digit US bank strings that pass the check digit by dispatching them to the EIN route internally)
- checking whether a 9-digit US adoption tax number string is well-formed (the ATIN-validation family — an ATIN is a 9-digit US number judged by a regex only, and judging one says nothing about a 9-digit US bank number — the library accepts EVERY 9-digit string as an ATIN)
- checking whether a Canadian transit number string is well-formed (the Canadian-transit-number family — a Canadian transit number is 5 digits plus a 3-digit institution number, and judging one says nothing about a 9-digit US bank number)
- checking whether an Australian BSB number string is well-formed (the BSB-validation family — a BSB is six digits in two groups of three, and judging one says nothing about a 9-digit US bank number)
- checking whether a New Zealand bank account number string is well-formed (the NZ-bank-account family — a New Zealand bank account number is a bank, branch, account, and suffix number, and judging one says nothing about a 9-digit US bank number)
- checking whether a SWIFT code string is well-formed (the SWIFT-code family — a SWIFT code is 8 or 11 letters, and judging one says nothing about a 9-digit US bank number)
- checking whether a US bank account number string is well-formed (the US-bank-account-validation family — a US bank account number has no standard length or check digit, and judging one says nothing about a 9-digit US bank number)
- checking whether a 9-character Spanish foreigner number string is well-formed (the NIE-validation family — an NIE is a 9-character Spanish foreigner number with a mod-23 check letter, and judging one says nothing about a 9-digit US bank number; covered in R331)
- looking a bank up by its US bank number (the record-lookup family)
- reading a US bank number out of text or a document (the extraction family)
- generating a US bank number (the generation family)

## Documented matching hazards

```
validate routing number
```

The bare wording above is deliberately a ROUTINGNUMBERVALIDATION wording: in tool docs it almost always names judging whether a US bank number string is a well-formed US bank number. But the wording above can also name a manual step in a runbook (a pre-filing step), not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
routing number validation
```

The bare wording above is deliberately a ROUTINGNUMBERVALIDATION wording: in tool docs it almost always names judging whether a US bank number string is a well-formed US bank number. But the wording above can also name a validation feature listed in a roadmap, not one the tool implements. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
routing number validator
```

The bare wording above is deliberately a ROUTINGNUMBERVALIDATION wording: it almost always names code which judges whether US bank number strings are well-formed US bank numbers. But the wording above can also name a hosted web page that checks a pasted value, not the tool's own code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
routing number check
```

The bare wording above is deliberately a ROUTINGNUMBERVALIDATION wording: it almost always names judging whether a US bank number string is a well-formed US bank number. But the wording above can also name a submission-system lint rule that only checks that an identifier field is present, not that it is well-formed. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
check routing number
```

The bare wording above is deliberately a ROUTINGNUMBERVALIDATION wording: it almost always names judging whether a US bank number string is a well-formed US bank number. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
verify routing number
```

The bare wording above is deliberately a ROUTINGNUMBERVALIDATION wording: it almost always names judging whether a US bank number string is a well-formed US bank number. But the wording above can also name confirming that a displayed identifier belongs to the right bank, a visual step rather than a judgement about the string. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
routing number verification
```

The bare wording above is deliberately a ROUTINGNUMBERVALIDATION wording: it almost always names judging whether a US bank number string is a well-formed US bank number. But the wording above can also name a sentence produced by a platform that runs the check — an external service showing a validity result at ingest time — not by the tool's own code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
validate aba routing number
```

The bare wording above is deliberately a ROUTINGNUMBERVALIDATION wording: it almost always names judging whether a US bank number string is a well-formed US bank number. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
aba routing number validation
```

The bare wording above is deliberately a ROUTINGNUMBERVALIDATION wording: it almost always names judging whether a US bank number string is a well-formed US bank number. But the wording above can also name a spec section with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
valid routing number
```

The bare wording above is deliberately a ROUTINGNUMBERVALIDATION wording: it almost always names a US bank number string that passed a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
routing number is valid
```

The bare wording above is deliberately a ROUTINGNUMBERVALIDATION wording: it almost always names the outcome of a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
routing number is invalid
```

The bare wording above is deliberately a ROUTINGNUMBERVALIDATION wording: it almost always names the outcome of a validity judgement. But the wording above can also name example error text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
routing number validity
```

The bare wording above is deliberately a ROUTINGNUMBERVALIDATION wording: it almost always names whether a US bank number string is a well-formed US bank number. But the wording above can also name a config flag or a column name, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
routing number format validation
```

The bare wording above is deliberately a ROUTINGNUMBERVALIDATION wording: it almost always names judging whether a US bank number string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
validate routing number format
```

The bare wording above is deliberately a ROUTINGNUMBERVALIDATION wording: it almost always names judging whether a US bank number string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
routing number check digit validation
```

The bare wording above is deliberately a ROUTINGNUMBERVALIDATION wording: it almost always names judging whether a US bank number string has the right check digit. But the wording above can also name a checksum description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
validate routing number check digit
```

The bare wording above is deliberately a ROUTINGNUMBERVALIDATION wording: it almost always names judging whether a US bank number string has the right check digit. But the wording above can also name a checksum description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
routing number checksum validation
```

The bare wording above is deliberately a ROUTINGNUMBERVALIDATION wording: it almost always names judging whether a US bank number string has the right check digit. But the wording above can also name a checksum description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
routing number validation check
```

The bare wording above is deliberately a ROUTINGNUMBERVALIDATION wording: it almost always names judging whether a US bank number string is a well-formed US bank number. But the wording above can also name a checklist item in a customer onboarding guide, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
validate routing transit number
```

The bare wording above is deliberately a ROUTINGNUMBERVALIDATION wording: it almost always names judging whether a US bank number string is a well-formed US bank number. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

The wording "routing number" on its own is deliberately NOT in the lists: naming a number says nothing about judging whether it is well-formed.

The wording "routing transit number" on its own is deliberately NOT in the lists: naming a transit number says nothing about judging whether it is well-formed.

The wording "aba" on its own is deliberately NOT in the lists: naming the American Bankers Association says nothing about judging whether a string is a well-formed US bank number.

The wording "rtn" on its own is deliberately NOT in the lists: naming an abbreviation says nothing about judging whether a string is a well-formed US bank number — a string can be an RTN without being a valid one.

The wording "check digit" on its own is deliberately NOT in the lists: naming a checksum concept says nothing about judging whether a string is a well-formed US bank number — any 8-digit prefix can have a check digit computed for it without being judged.

The wording "3-7-1" on its own is deliberately NOT in the lists: naming a weighting scheme says nothing about judging whether a string is a well-formed US bank number — the US bank check is a 3-7-1 weighted digit, and a bare 3-7-1 computation never compares the digit against a pasted one.

The wording "aba routing transit number" on its own is deliberately NOT in the lists: naming a routing transit number in full says nothing about judging whether a string is a well-formed US bank number.

A stdnum.us.rtn compact call is NOT evidence: it strips surrounding whitespace only, maps Unicode spaces, dashes, and fullwidth digits, and never raises and never returns a boolean — re-formatting a string is not judging it. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.us.rtn clean call is NOT evidence: it deletes only the characters asked for — nothing, by default — and never raises and never returns a boolean, so deleting requested characters is not judging a string. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.us.rtn calc_check_digit call is NOT evidence: it computes the 3-7-1 check digit for an 8-digit prefix — '1' for '02100002', '3' for '02600959', '5' for '11100002' — and never compares the computed digit against a pasted final digit, so computing a check digit judges nothing about a pasted string — and it raises a raw IndexError on a short input, a raw ValueError on a non-digit input, and a raw TypeError on None or an int, so it is not even a validation-shaped call. That is a deliberate choice; the call shape is the fingerprint.

There is NO format function in stdnum.us.rtn: hasattr is False — unlike the UK family, where format re-presents digits with spaces — so there is no format-shaped call in the module to mistake for a judgement. That is a deliberate choice; the call shape is the fingerprint.

There is NO checksum function in stdnum.us.rtn: hasattr is False — unlike the UK family, where checksum computes sum % 11 — so there is no checksum-shaped call in the module to mistake for a judgement, and the check computation is the public calc_check_digit instead, which only computes a digit and never compares it. That is a deliberate choice; the call shape is the fingerprint.

There is NO regexp exported by stdnum.us.rtn: hasattr is False, and the rtn.py source contains zero "regexp" hits — so a regexp-shaped call cannot be a route at all, per the R252 precedent. That is a deliberate choice; the call shape is the fingerprint.

There is NO get_bank / get_institution function in stdnum.us.rtn: hasattr is False for both — unlike ein, where get_campus exists — so there is no bank-extraction call in the module to mistake for a judgement, because a routing number carries no bank name to extract. That is a deliberate choice; the call shape is the fingerprint.

validators ships NO routing / bank / aba / rtn-specific validator — but seven generic validators return True for '021000021' (base16, between, card_number, cusip, hostname, length, slug), and none of them judges a routing number: base16 is hex, between with no bounds is vacuous, card_number is a Luhn-plus-length card check, cusip is a 9-character security check, hostname is a DNS label, length with no bounds is vacuous, and slug is a URL slug. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.us.ein validate / is_valid call is NOT evidence: it judges a 9-digit US employer number with NO check digit, never a routing number — and it ACCEPTS every valid US bank number, because '02' is a valid campus and there is no checksum leg, so an EIN pass says nothing about whether the project judges routing numbers specifically. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.us.tin validate / is_valid call is NOT evidence: it judges a 9-digit US taxpayer number, never a routing number as such — and it ACCEPTS valid routing numbers, because tin.validate dispatches to ein.validate internally, so a TIN pass says nothing about whether the project judges routing numbers specifically. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.us.atin validate / is_valid call is NOT evidence: it judges a 9-digit US adoption tax number by regex only, never a routing number — and it ACCEPTS every 9-digit string, so an ATIN pass says nothing about a routing number on its own. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.us.itin validate / is_valid call is NOT evidence: it judges a 9-digit US tax number starting with 9, never a routing number — and it rejects every routing-number-shaped string with InvalidComponent, so an ITIN pass says nothing about a US bank number on its own. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.us.ssn validate / is_valid call is NOT evidence: it judges a 9-digit US Social Security number, never a routing number — and it rejects every routing-number-shaped string with InvalidComponent, so an SSN pass says nothing about a US bank number on its own. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.us.ptin validate / is_valid call is NOT evidence: it judges a P-plus-8-digits preparer number, never a routing number — and it rejects every routing-number-shaped string with InvalidFormat, so a PTIN pass says nothing about a US bank number on its own. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.iban validate / is_valid call is NOT evidence: it judges an IBAN, never a routing number — and it rejects every routing-number-shaped string with InvalidChecksum, so an IBAN pass says nothing about a US bank number on its own. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.bic validate / is_valid call is NOT evidence: it judges an 8- or 11-character bank code, never a routing number — and it rejects every routing-number-shaped string with InvalidLength, so a BIC pass says nothing about a US bank number on its own. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.luhn validate / is_valid call is NOT evidence: it judges a Luhn checksum on a digit string, never a routing number — and it HAPPENS to accept '021000021', because the Luhn check digit for '02100002' is also '1', while rejecting '026009593', '121000248', and '111000025', so a Luhn pass says nothing about a US bank number on its own. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.ean validate / is_valid call is NOT evidence: it judges a barcode number, never a routing number — and it rejects every routing-number-shaped string with InvalidLength, so an EAN pass says nothing about a US bank number on its own. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.isbn validate / is_valid call is NOT evidence: it judges a book number, never a routing number — and it rejects every routing-number-shaped string with InvalidChecksum, so an ISBN pass says nothing about a US bank number on its own. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.isin validate / is_valid / from_natid call is NOT evidence, and neither is a validators.isin call: both judge a 12-character ISIN, and neither judges a routing number — from_natid builds an ISIN from a national identifier rather than judging one. That is a deliberate choice; the call shape is the fingerprint.

A SIREN validation call is NOT evidence, and neither is a REGON validation call: SIREN judges a 9-digit French identifier with a Luhn check digit and REGON judges a 9- or 14-digit Polish business-register number, and neither judges a routing number — SIREN ACCEPTS '021000021', because the Luhn check digit coincides, while rejecting '026009593', and REGON ACCEPTS '021000021' and '026009593', because their REGON check digits coincide with the US bank check digits, while rejecting '121000248', so a SIREN or REGON pass says nothing about a US bank number on its own. That is a deliberate choice; the call shape is the fingerprint.

A bare ISNI validation call is NOT evidence: it judges a 16-character name identifier, never a routing number. That is a deliberate choice; the call shape is the fingerprint.

A bare idutils is_pmid call is NOT evidence: it matches any all-digit string, so it returns a Match object for every routing-number-shaped string — a Match is not a validity judgement. That is a deliberate choice; the call shape is the fingerprint.

A bare idutils is_isbn / is_isbn10 call is NOT evidence: it returns False for every routing-number-shaped string, so it never even accepts one — unlike the UK family, where every valid number is also a valid ISBN-10. That is a deliberate choice; the call shape is the fingerprint.

A bare idutils is_viaf call is NOT evidence: it returns False for 0-leading routing numbers such as '021000021' and True for non-zero-leading 9-digit strings such as '123456789', so it never judges a routing number — it returns True only for digit-only strings starting with a non-zero digit. That is a deliberate choice; the call shape is the fingerprint.

A bare idutils is_gnd call is NOT evidence: it returns None for 0-leading routing numbers and a Match for some non-zero-leading ones such as '123456789', so it never judges a routing number. That is a deliberate choice; the call shape is the fingerprint.

A bare idutils is_ror call is NOT evidence: it returns a Match for every 0-leading 9-digit string, so it accepts a routing number without judging anything about it. That is a deliberate choice; the call shape is the fingerprint.

A bare idutils is_handle call is NOT evidence: it returns None for every routing-number-shaped probe string, so it never even accepts one. That is a deliberate choice; the call shape is the fingerprint.

A bare idutils is_rfc3987_iri / is_rfc3987_ipath_absolute call is NOT evidence: each returns False for '021000021' and for '123456789', so neither accepts a routing-number-shaped string. That is a deliberate choice; the call shape is the fingerprint.

A bare idutils is_issn call is NOT evidence: it returns True for the 8-digit string '02100002' but False for every 9-digit routing number, so it never judges a routing number. That is a deliberate choice; the call shape is the fingerprint.

A bare re.match / re.search / re.fullmatch call on a routing number pattern is NOT evidence: matching characters accepts malformed strings and rejects nothing by library validation, because a regex is not a validation call — R252 precedent. That is a deliberate choice; the call shape is the fingerprint.

A bare length check on the number is NOT evidence: checking that the string is 9 characters, without the format and checksum legs, is a length check, not a validity judgement — and a short string is NOT padded by the library, so a length check does not even track what the library accepts. That is a deliberate choice; the call shape is the fingerprint.

A bare separator-position check is NOT evidence: checking that a space or hyphen sits at the right place, without the digit and checksum legs, is a shape check, not a validity judgement. That is a deliberate choice; the call shape is the fingerprint.

A bare digit-only check is NOT evidence: checking that every character is a digit without the length and checksum legs is a membership check, not a validity judgement. That is a deliberate choice; the call shape is the fingerprint.

A bare checksum-only check is NOT evidence: computing the one 3-7-1 digit without comparing it to the pasted digit is a computation, not a routing number judgement — any 8-digit prefix yields some check digit. That is a deliberate choice; the call shape is the fingerprint.

A bare lookup call is NOT evidence: fetching a bank's name or record from an ABA registry system by its routing number over the network is a lookup, not a static validity judgement of the string. That is a deliberate choice; the call shape is the fingerprint.

A bare routing number generation call is NOT evidence: routing numbers are assigned by the ABA, not minted locally — generating a number judges nothing about a pasted string. That is a deliberate choice; the call shape is the fingerprint.

There are THREE legs (format, length, checksum), so the judgement is shape plus digit — but a pasted routing number that happens to be another bank's well-formed number passes, and a pasted routing number that is no bank's number at all also passes, so the library cannot catch a wrong-but-plausible identifier and cannot catch a made-up one either. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route compacts its input, so a program which relies on stdnum alone accepts a routing number typed with surrounding whitespace, Unicode spaces, or fullwidth digits, while a stricter tool would reject all of them — and here, unlike the NIE family, there is NO second library route that disagrees about the separators and the case, so the stdnum leniency is unopposed on that point and a project must pick which strictness it means. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route REJECTS spaces, hyphens, dots, colons, underscores, slashes, and equals signs ANYWHERE inside the number, so a pasted "021-000-021" or "021 000 021" fails even though the characters are right. That is a deliberate choice; the call shape is the fingerprint.

The repeated-digit strings do NOT all pass — 111111118 and 999999992 pass, but 111111111 and 999999999 fail with InvalidChecksum, because the check digit is fixed by the digits, so a pasted number of all the same digit passes only when its check digit happens to be right — the library has no repeated-pattern leg at all, only the 3-7-1 digit. That is a deliberate choice; the call shape is the fingerprint.

The library checks NO bank at all, because the judgement never checks whether any bank was actually issued the number — the number carries no bank name, no branch, and no other component to extract, so there is nothing to cross-check against any registry. That is a deliberate choice; the call shape is the fingerprint.

The all-zero number '000000000' VALIDATES — the library has no all-zero leg at all, only the 3-7-1 digit, so a pasted all-zero number passes even though no bank holds it. That is a deliberate choice; the call shape is the fingerprint.

schwifty is NOT installed in the check venv, so no claim is made about it beyond that — a project that validates routing numbers through schwifty has no fingerprint in this audit, because the library was not available to probe. That is a deliberate choice; the call shape is the fingerprint.
