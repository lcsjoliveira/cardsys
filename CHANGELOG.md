# Changelog
All notable changes to CardSys project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## Release [0.21.15] - 2022-03-11
### Fix
- Adjust to get invoice due date [Lucas Oliveira](https://github.com/lcsjoliveira)

## Release [0.21.14] - 2022-02-23
### Fix
- Error mapped to due date change [Lucas Oliveira](https://github.com/lcsjoliveira)

## Release [0.21.13] - 2022-01-26
### Fix
- Mapped "Card not yet unblocked" error [Daniel Delgado](https://github.com/aerosdan)

## Release [0.21.12] - 2021-11-11
### Fixed
- Added option to mask sensitive data on get cards [Leonardo Said](https://github.com/leonardosaid)

## Release [0.21.11] - 2021-10-26
### Fixed
- Fixed "status code at card return" error [George Matheus](https://github.com/georgematheuslima)

## Release [0.21.10] - 2021-10-20
### Fixed
- Mapped "failed to change card invoice expire day" error [Leonardo Said](https://github.com/leonardosaid)

## Release [0.21.9] - 2021-10-18
### Changed
- Log level on RequestError exceptions [Leonardo Said](https://github.com/leonardosaid)

## Release [0.21.8] - 2021-09-01
### Fixed
- Swagger update [Allan Santos](https://github.com/allsou)

## Release [0.21.7] - 2021-08-26
### Fixed
- Correction in password change message [Lucas Oliveira](https://github.com/lcsjoliveira)

## Release [0.21.6] - 2021-08-25
### Fixed
- Error code change to update email [Lucas Oliveira](https://github.com/lcsjoliveira)

## Release [0.21.5] - 2021-08-24
### Fixed
- Json decode when subscreibe ecoinvoice [Hugo Silva](https://github.com/hugoferreiras)
- Handle duplicated email at ecoinvoice [Hugo Silva](https://github.com/hugoferreiras)

## Release [0.21.4] - 2021-08-20
### Fixed
- Error mapped to invalid email [Lucas Oliveira](https://github.com/lcsjoliveira)

## Release [0.21.3] - 2021-08-10
### Fixed
- Error mapped when trying to join eco-invoice [Lucas Oliveira](https://github.com/lcsjoliveira)

## Release [0.21.2] - 2021-08-10
### Fixed
- Hiding blocked card number at list [Allan Santos](https://github.com/allsou)

## Release [0.21.1] - 2021-08-05
### Changed
- Response ok when card API returns OK at temporary endpoint [Allan Santos](https://github.com/allsou)

## Release [0.21.0] - 2021-07-13
### Changed
- Add ecoinvoice email update [Hugo Silva](https://github.com/hugoferreiras)

## Release [0.20.13] - 2021-07-16
### Changed
- Change in endpoint integration validate password with proxy API [Lucas Oliveira](https://github.com/lcsjoliveira)

## Release [0.20.12] - 2021-07-15
### Added
- Analyzing block client reasons status for card [Mateus Souza](https://github.com/mateusmsouza)

## Release [0.20.11] - 2021-07-16
### Fixed
- Error code correction [Lucas Oliveira](https://github.com/lcsjoliveira)

## Release [0.20.10] - 2021-07-06
### Changed
- Update swagger [Mateus Souza](https://github.com/mateusmsouza)

## Release [0.20.11] - 2021-07-28
### Fixed
- Adjust not to return empty cards [Lucas Oliveira](https://github.com/lcsjoliveira)

## Release [0.20.10] - 2021-07-15
### Fixed
- Change log level in increase limit endpoint [Carlos Oliveira](https://github.com/CarlosEDSO)

## Release [0.20.9] - 2021-07-06
### Fixed
- Change to return empty string when receiving zero card on invoice [Lucas Oliveira](https://github.com/lcsjoliveira)

## Release [0.20.8] - 2021-06-28
### Changed
- Revert API Proxy url 2 to normal one in get card contact [Leonardo Said](https://github.com/leonardosaid)

## Release [0.20.7] - 2021-06-25
### Fixed
- Show temporary card and hide definitive card when it's available [Mateus Souza](https://github.com/mateusmsouza)

## Release [0.20.6] - 2021-06-24
### Fixed
- Fix day to do calculation [Ramiro Alvaro](https://github.com/ramiroalvaro)

## Release [0.20.5] - 2021-06-24
### Fixed
- Return permanent card instead temporary when permanently unblocking it [Mateus Souza](https://github.com/mateusmsouza)

## Release [0.20.4] - 2021-06-23
### Fixed
- Detales route adjustment was returning error when card does not have contact data [Lucas Oliveira](https://github.com/lcsjoliveira)

## Release [0.20.3] - 2021-06-22
### Changed
- Validate password url to 5th one [Leonardo Said](https://github.com/leonardosaid)

## Release [0.20.2] - 2021-06-21
### Added
- Added proxy API error message [Lucas Oliveira](https://github.com/lcsjoliveira)

## Release [0.20.1] - 2021-06-18
### Fixed
- Unblock permanent error messages [Leonardo Said](https://github.com/leonardosaid)

## Release [0.20.0] - 2021-06-11
### Added
- card number at transactions [Allan Santos](https://github.com/allsou)

## Release [0.19.5] - 2021-06-11
### Fixed
- Fake invoice code set to empty string [Leonardo Said](https://github.com/leonardosaid)
- Fake invoice status set to None [Leonardo Said](https://github.com/leonardosaid)

## Release [0.19.4] - 2021-06-08
### Fixed
- Removing sensitive data from logs [Lucas Oliveira](https://github.com/lcsjoliveira)

## Release [0.19.3] - 2021-06-08
### Added
- Ordered cards list [Ramiro Alvaro](https://github.com/ramiroalvaro)

## Release [0.19.2] - 2021-06-08
### Fixed
- Fake invoice code set to -1 [Leonardo Said](https://github.com/leonardosaid)

## Release [0.19.1] - 2021-06-02
### Fixed
- DMCard Proxy invoice parser to include empty invoices [Leonardo Said](https://github.com/leonardosaid)

## Release [0.19.0] - 2021-05-31
### Added
- Added unblock token endpoint [Ramiro Alvaro](https://github.com/ramiroalvaro)

## Release [0.18.2] - 2021-05-31
### Added
- DMCard Proxy API URL 3 [Leonardo Said](https://github.com/leonardosaid)

## Release [0.18.1] - 2021-05-28
### Added
- DMCard Proxy API URL 2 [Leonardo Said](https://github.com/leonardosaid)

## Release [0.18.0] - 2021-05-27
### Added
- Added unblock permanent endpoint [Ramiro Alvaro](https://github.com/ramiroalvaro)

## Release [0.17.3] - 2021-05-27
### Added
- Add check if the card belongs to the user in change password [Ramiro Alvaro](https://github.com/ramiroalvaro)

## Release [0.17.2] - 2021-05-24
### Added
- Add contact data on the cardsys route [Lucas Oliveira](https://github.com/lcsjoliveira)

## Release [0.17.1] - 2021-05-24
### Fixed
- Adding password field created in the card listing [Lucas Oliveira](https://github.com/lcsjoliveira)

## Release [0.17.0] - 2021-05-20
### Added
- Added details endpoint [Ramiro Alvaro](https://github.com/ramiroalvaro)

## Release [0.16.1] - 2021-05-20
### Fixed
- Error message handle [Allan Santos](https://github.com/allsou)

## Release [0.16.0] - 2021-05-20
### Added
- Route to subscribe to Ecoinvoice [Mateus Souza](https://github.com/mateusmsouza)

## Release [0.15.6] - 2021-05-18
### Added
- Add revolved status to invoices [Ramiro Alvaro](https://github.com/ramiroalvaro)

## Release [0.15.5] - 2021-05-18
### Changed
- Changed route to get contact info [Ramiro Alvaro](https://github.com/ramiroalvaro)

## Release [0.15.4] - 2021-05-14
### Fixed
- Fix code error messages [Ramiro Alvaro](https://github.com/ramiroalvaro)

## Release [0.15.3] - 2021-05-13
### Fixed
- Fix client without credit card [Ramiro Alvaro](https://github.com/ramiroalvaro)

## Release [0.15.2] - 2021-05-12
### Fixed
- Fix change password path [Ramiro Alvaro](https://github.com/ramiroalvaro)

## Release [0.15.1] - 2021-05-06
### Added
- Creation of the route to validate the card password [Lucas Oliveira](https://github.com/lcsjoliveira)

## Release [0.15.0] - 2021-05-10
### Added
- Added verify password endpoint [Ramiro Alvaro](https://github.com/ramiroalvaro)
### Fixed
- Error message handle [Allan Santos](https://github.com/allsou)

## Release [0.14.4] - 2021-05-07
### Fixed
- Error not mapping [Ramiro Alvaro](https://github.com/ramiroalvaro)

## Release [0.14.3] - 2021-05-07
### Changed
- Mapping dates from card API [Mateus Souza](https://github.com/mateusmsouza)

## Release [0.14.2] - 2021-04-29
### Added
- Error mapping for increase limit not allowed [Mateus Souza](https://github.com/mateusmsouza)

## Release [0.14.1] - 2021-04-29
### Added
- Error mapping [Ramiro Alvaro](https://github.com/ramiroalvaro)

## Release [0.14.0] - 2021-04-26
### Added
- Added increase limit endpoint [Ramiro Alvaro](https://github.com/ramiroalvaro)

## Release [0.13.0] - 2021-04-29
### Fixed
- Adjustment in the invoice response fields [Lucas Oliveira](https://github.com/lcsjoliveira)

## Release [0.12.5] - 2021-04-26
### Fixed
- Using a not duplicated error code for CARD_BLOCKED_TOO_MANY_ATTEMPTS message [Mateus Souza](https://github.com/mateusmsouza)

## Release [0.12.4] - 2021-04-23
### Fixed
- Fix empty list invoices handle [Allan Santos](https://github.com/allsou)

## Release [0.12.3] - 2021-04-19
### Fixed
- Hide canceled cards from get cards list [Leonardo Said](https://github.com/leonardosaid)

## Release [0.12.2] - 2021-04-19
### Fixed
- Fix Content-Type error [Ramiro Alvaro](https://github.com/ramiroalvaro)

## Release [0.12.1] - 2021-04-16
### Fixed
- Fix error messages [Ramiro Alvaro](https://github.com/ramiroalvaro)

## Release [0.12.0] - 2021-04-08
### Added
- Added temporary password endpoint [Ramiro Alvaro](https://github.com/ramiroalvaro)

## Release [0.11.2] - 2021-04-08
### Changed
- Parsers of invoice to invoice line [Allan Santos](https://github.com/allsou)
### Added
- Card validation by tax_id [Allan Santos](https://github.com/allsou)

## Release [0.11.1] - 2021-04-07
### Changed
- Card id parsed on cardsys [Mateus Souza](https://github.com/mateusmsouza)

## Release [0.11.0] - 2021-04-06
### Added
- DMCard endpoint to get card contact [Ramiro Alvaro](https://github.com/ramiroalvaro)

## Release [0.10.5] - 2021-04-08
### Fixed
- Card and associated lock was returning the same status [Lucas Oliveira](https://github.com/lcsjoliveira)

## Release [0.10.4] - 2021-04-06
### Changed
- Adjust the list of cards to show the expiration date of the card and invoice [Lucas Oliveira](https://github.com/lcsjoliveira)

## Release [0.10.3] - 2021-04-06
### Changed
- Refactor get invoices endpoint [Ramiro Alvaro](https://github.com/ramiroalvaro)

## Release [0.10.2] - 2021-04-05
### Fixed
- Error message recently changed due date [Ramiro Alvaro](https://github.com/ramiroalvaro)

## Release [0.10.1] - 2021-04-05
### Fixed
- Integration DCVC to DMCard API proxy [Mateus Souza](https://github.com/mateusmsouza)

## Release [0.10.0] - 2021-04-01
### Added
- Added key invoice_expiration_editing [Ramiro Alvaro](https://github.com/ramiroalvaro)

## Release [0.9.0] - 2021-04-01
### Changed
- Card parser based on client_status [Allan Santos](https://github.com/allsou)

## Release [0.8.17] - 2021-03-23
### Fixed
- Error in the endpoint of changing card password [Lucas Oliveira](https://github.com/lcsjoliveira)

## Release [0.8.17] - 2021-03-30
### Changed
- DMCard endpoint to get invoice expiration [Ramiro Alvaro](https://github.com/ramiroalvaro)

## Release [0.8.16] - 2021-03-26
### Changed
- DMCard endpoint to get dynamic CVC card [Mateus Souza](https://github.com/mateusmsouza)

## Release [0.8.15] - 2021-03-24
### Added
- DMCard messages handling [Allan Santos](https://github.com/allsou)

## Release [0.8.14] - 2021-03-25
### Fixed
- Block and unblock connection to use proxy api [Leonardo Said](https://github.com/leonardosaid)

## Release [0.8.13] - 2021-03-24
### Fixed
- Get cards invalid create_at field and fixed client_reason var type [Leonardo Said](https://github.com/leonardosaid)

## Release [0.8.12] - 2021-03-18
### Added
- Added key closing_invoice_date in card invoices [Ramiro Alvaro](https://github.com/ramiroalvaro)

## Release [0.8.11] - 2021-03-16
### Added
- Added key closing_invoice_date and expiration_date in card [Ramiro Alvaro](https://github.com/ramiroalvaro)

## Release [0.8.10] - 2021-03-11
### Fixed
- Encode card id before create http requisitions to DMCard server [Mateus Souza](https://github.com/mateusmsouza)

## Release [0.8.9] - 2021-03-10
### Added
- Added key is_expired in card [Ramiro Alvaro](https://github.com/ramiroalvaro)

## Release [0.8.8] - 2021-03-09
### Added
- Added integration to change card password [Mateus Souza](https://github.com/mateusmsouza)

## Release [0.8.7] - 2021-03-16
### Added
- Added key pdf_url in invoices endpoint [Ramiro Alvaro](https://github.com/ramiroalvaro)

## Release [0.8.6] - 2021-03-16
### Added
- Added invoices endpoint [Ramiro Alvaro](https://github.com/ramiroalvaro)

## Release [0.8.5] - 2021-02-22
### Added
- Added key is_provisional and provisional_card_link in card [Ramiro Alvaro](https://github.com/ramiroalvaro)

## Release [0.8.4] - 2021-02-22
### Added
- Added key card_type in card [Ramiro Alvaro](https://github.com/ramiroalvaro)

## Release [0.8.3] - 2021-02-16
### Changed
- Parse cards before returning to API consumer [Mateus Souza](https://github.com/mateusmsouza)

## Release [0.8.2] - 2021-02-24
### Added
- Integration with DMCard for invoice expiration card [Ramiro Alvaro](https://github.com/ramiroalvaro)

## Release [0.8.1] - 2021-02-17
### Added
- Integration with DMCard for CVC card [Ramiro Alvaro](https://github.com/ramiroalvaro)

## Release [0.8.0] - 2021-02-16
### Added
- Integration with DMCard for card block and unblock [Ramiro Alvaro](https://github.com/ramiroalvaro)

## Release [0.7.2] - 2021-03-01
### Added
- Added invoice expiration endpoint [Marcio Leite](https://github.com/Marcio-Leite)

## Release [0.7.1] - 2021-02-09
### Changed
- Use card mock to get card transactions [Marcio Leite](https://github.com/Marcio-Leite)

## Release [0.7.0] - 2021-27-01
### Changed
-  Remove whitelist [Ramiro Alvaro](https://github.com/RamiroAlvaro)

## Release [0.6.3] - 2021-12-01
### Changed
- Alternative to use mock at staging [Allan Santos](https://github.com/allsou)

## Release [0.6.2] - 2020-12-01
### Changed
- Deploy configs [Allan Santos](https://github.com/allsou)

## Release [0.6.1] - 2020-10-22
### Fixed
- Get next month for card invoice [Marcio Leite](https://github.com/Marcio-Leite)


## Release [0.6.0] - 2020-08-28
### Changed
- Refactor unit tests [Allan Santos](https://github.com/allsou)


## Release [0.5.2] - 2020-08-06
### Fixed
- Validate informed card number [Marcio Leite](https://github.com/Marcio-Leite)


## Release [0.5.1] - 2020-07-30
### Fixed
- Check whitelist to return card list [Mateus Souza](https://github.com/mateusmsouza)


## Release [0.5.0] - 2020-07-22
### Add
- Check whitelist to return card list [Marcio Leite](https://github.com/Marcio-Leite)


## Release [0.4.2] - 2020-07-28
### Fixed
- Returning none in months to card invoice [Allan Santos](https://github.com/allsou)


## Release [0.4.1] - 2020-07-24
### Fixed
- Remove transactions with NULL date [Hugo Silva](https://github.com/hugoferreiras)


## Release [0.4.0] - 2020-07-21
### Add
- New endpoint to return month and year [Allan Santos](https://github.com/allsou)


## Release [0.3.2] - 2020-07-15
### Fixed
- Fix keyword argument on get card transactions action [Mateus Souza](https://github.com/mateusmsouza)


## Release [0.3.1] - 2020-07-14
### Fixed
- Transaction type converted to lower casa [Hugo Silva](https://github.com/hugoferreiras)


## Release [0.3.0] - 2020-06-12
### Changed
- Add SSM envs variable [Hugo Silva](https://github.com/hugoferreiras)


## Release [0.2.0] - 2020-05-27
### Added
- Get card transactions. [Hugo Silva](https://github.com/hugoferreiras)


## Release [0.1.1] - 2020-05-12
### Added
- Validation to check if DMCard response is a list to not broke the app returning an object. [Allan Santos](https://github.com/allsou)


## Release [0.1.0] - 2020-04-14
### Added
- Docker compose to test [Jailson Dias](https://github.com/jailson-dias)


### Changed
- pylint verificatons [Jailson Dias](https://github.com/jailson-dias)
- Makefile to use docker compose [Jailson Dias](https://github.com/jailson-dias)
- Update README.md file to new Makefile [Jailson Dias](https://github.com/jailson-dias)
