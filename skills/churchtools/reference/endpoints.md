# ChurchTools API – Endpoint-Index

Generiert aus OpenAPI 3.1.0 von elkw1608.krz.tools (ChurchTools 3.137.1). Basis-URL: `https://elkw1608.krz.tools/api`.
`*` = Pflicht-Query-Parameter, `[body]` = JSON-Request-Body. Details: `ct.ps1 describe <pfad> [METHOD]`.

## Bereiche

- Absence (6)
- Address (5)
- Admin (8)
- Agenda (27)
- Bulk (2)
- Bulkletter (6)
- Calendar (27)
- Campus (5)
- Chat (4)
- Checkin (3)
- Contact Label (5)
- DB Fields (11)
- Department (1)
- DomainObjects (2)
- DynamicGroups (6)
- Email (3)
- EvangelischeTermine (3)
- Event (30)
- Fact (8)
- Field (1)
- File (14)
- Finance (129)
- Follow-Up (13)
- FurtherLink (5)
- General (18)
- Group (104)
- GroupHomepage (9)
- HtmlTemplate (9)
- Job (1)
- Language (1)
- MasterData (5)
- Note (5)
- Permission (18)
- Person (70)
- Placeholder (2)
- Post (26)
- Profile (4)
- Queue (2)
- Relationship Type (5)
- Resource (11)
- Routine (3)
- Service & Service Groups (10)
- Song (21)
- Status (5)
- Subscription (4)
- Sync (42)
- Tag (9)
- Translation (4)
- Widgets (3)
- Wiki (13)
- Hidden (81)

## Absence

- `GET /groups/{groupId}/absences` ?from,to,order_direction — Fetch all absences for persons in a group
- `GET /persons/{personId}/absences` ?from,to,order_direction — Fetch all absences for a person
- `POST /persons/{personId}/absences` [body] — Create new absence for person
- `GET /persons/{personId}/absences/{id}` — Fetch one absence
- `PUT /persons/{personId}/absences/{id}` [body] — Update absence
- `DELETE /persons/{personId}/absences/{id}` — Delete absence

## Address

- `GET /addresses/search` ?query* — Search for addresses
- `GET /addresses/{domainType}/{domainIdentifier}` — Get addresses by domain object
- `POST /addresses/{domainType}/{domainIdentifier}` [body] — Create an address for a domain object
- `PUT /addresses/{domainType}/{domainIdentifier}/{addressId}` [body] — Update an address
- `DELETE /addresses/{domainType}/{domainIdentifier}/{addressId}` — Delete an address

## Admin

- `GET /logs` ?message,levels[],before,after,person_id,page,limit — Get all log messages
- `GET /logs/statistics/login` ?order_by,page,limit
- `GET /logs/{id}` — Get a log message
- `GET /securitylevels` — get all securitylevels
- `GET /securitylevels/{id}` — Get a particular security level
- `POST /securitylevels/{id}` [body] — Create a new security Level
- `PATCH /securitylevels/{id}` ?forcereorder [body] — Update the security level
- `DELETE /securitylevels/{id}` ?dry_run — Delete the Security Level

## Agenda

- `POST /agendas/send` [body] — Send agenda email to recipients (deprecated)
- `GET /agendatemplates` — Get all agenda templates
- `POST /agendatemplates` [body] — Create agenda template
- `GET /agendatemplates/{agendaId}` — Get agenda template
- `PUT /agendatemplates/{agendaId}` [body] — Update agenda template
- `DELETE /agendatemplates/{agendaId}` ?dryRun — Delete agenda template
- `POST /agendatemplates/{agendaId}/export` ?format* [body] — Export agenda template
- `POST /agendatemplates/{agendaId}/items` ?after_id,before_id [body] — Create agenda template item
- `PUT /agendatemplates/{agendaId}/items/{itemId}` [body] — Update agenda template item
- `DELETE /agendatemplates/{agendaId}/items/{itemId}` — Delete agenda template item
- `PUT /agendatemplates/{agendaId}/items/{itemId}/servicegroups/{serviceGroupId}` [body] — Add or update service group note for agenda template item
- `DELETE /agendatemplates/{agendaId}/items/{itemId}/servicegroups/{serviceGroupId}` — Delete service group note from agenda template item
- `GET /events/{eventId}/agenda` — Get agenda for event
- `PUT /events/{eventId}/agenda` ?template_id,event_id [body] — Create or update agenda
- `DELETE /events/{eventId}/agenda` — Delete agenda
- `POST /events/{eventId}/agenda/export` ?format* [body] — Export event agenda
- `POST /events/{eventId}/agenda/integrate` ?event_id* [body] — Integrate agenda with another event
- `POST /events/{eventId}/agenda/items` ?after_id,before_id [body] — Create agenda item
- `PUT /events/{eventId}/agenda/items/{itemId}` ?after_id,before_id [body] — Update agenda item
- `DELETE /events/{eventId}/agenda/items/{itemId}` — Delete agenda item
- `POST /events/{eventId}/agenda/items/{itemId}/hide` [body] — Hide agenda item for event
- `PUT /events/{eventId}/agenda/items/{itemId}/servicegroups/{serviceGroupId}` [body] — Add or update service group note for agenda item
- `DELETE /events/{eventId}/agenda/items/{itemId}/servicegroups/{serviceGroupId}` — Delete service group note from agenda item
- `POST /events/{eventId}/agenda/items/{itemId}/unhide` [body] — Unhide agenda item for event
- `POST /events/{eventId}/agenda/lock` [body] — Lock agenda
- `GET /events/{eventId}/agenda/songs` — Get All Songs of Agenda
- `POST /events/{eventId}/agenda/unlock` [body] — Unlock agenda

## Bulk

- `POST /bulkjobs/{domainType}/{jobKey}/enqueue` [body] — Enqueue bulk job
- `POST /bulkjobs/{domainType}/{jobKey}/infos` [body] — Calculate infos about bulk job

## Bulkletter

- `GET /bulkletters` — Get all bulkletters
- `POST /bulkletters` [body] — Create a bulkletter
- `POST /bulkletters/execute` — Execute pending bulkletter jobs
- `GET /bulkletters/{id}` — Get bulkletter
- `DELETE /bulkletters/{id}` — Delete bulkletter
- `GET /bulkletters/{id}/persons` — Get receivers of a bulkletter

## Calendar

- `GET /calendars` — Get all calendars
- `POST /calendars` [body] — Create new calendar
- `GET /calendars/appointments` ?calendar_ids[]*,include[],from,to,query — Get all appointments
- `GET /calendars/appointments/templates` — Get all appointment templates
- `POST /calendars/appointments/templates` [body] — Create new appointment template
- `GET /calendars/appointments/templates/{templateId}` — Get a appointment template
- `PUT /calendars/appointments/templates/{templateId}` [body] — Update a appointment template identified by id
- `DELETE /calendars/appointments/templates/{templateId}` — Delete an appointment template identified by id
- `GET /calendars/appointments/{appointmentId}/{startDate}` ?include[] — Get an appointment with all bookings and meeting requests
- `GET /calendars/{calendarId}` — Get a calendar
- `PUT /calendars/{calendarId}` [body] — Update a calendar
- `DELETE /calendars/{calendarId}` — Delete a calendar
- `GET /calendars/{calendarId}/appointments` ?from,to,query,include[] — Get all appointments of a calendar
- `POST /calendars/{calendarId}/appointments` [body] — Create a new appointment in a calendar
- `GET /calendars/{calendarId}/appointments/{appointmentId}` — Get an appointment
- `POST /calendars/{calendarId}/appointments/{appointmentId}` [body] — Split and update an appointment series
- `PUT /calendars/{calendarId}/appointments/{appointmentId}` [body] — Update an appointment
- `DELETE /calendars/{calendarId}/appointments/{appointmentId}` — Delete an appointment
- `POST /calendars/{calendarId}/appointments/{appointmentId}/changeimpact` ?additionals,appointmentId,endDate,exceptions,repeatFrequency,repeatId,repeatOption,repeatUntil,startDate — Get the change of impact of an appointment
- `GET /calendars/{calendarId}/appointments/{appointmentId}/meetingrequests` — Get all meeting requests of an appointment
- `POST /calendars/{calendarId}/appointments/{appointmentId}/meetingrequests` [body] — Create a new meeting request
- `PUT /calendars/{calendarId}/appointments/{appointmentId}/meetingrequests/{meetingRequestId}` [body] — Update a meeting request (deprecated)
- `DELETE /calendars/{calendarId}/appointments/{appointmentId}/meetingrequests/{meetingRequestId}` — Delete a meeting request
- `POST /calendars/{calendarId}/appointments/{appointmentId}/meetingrequests/{meetingRequestId}/{answer}` — Answer a meeting request
- `GET /calendars/{calendarId}/appointments/{appointmentId}/{startDate}` ?include[] — Get an appointment with all bookings and meeting requests
- `GET /calendars/{calendarId}/meetingrequestpersons` ?appointmentId — Get possible persons to request for meeting
- `POST /meetingrequests/reply` [body] — Handle ICS reply for meeting requests

## Campus

- `GET /campuses` — Get all campuses
- `POST /campuses` [body] — Create new campus
- `GET /campuses/{id}` — Get a campus
- `PUT /campuses/{id}` [body] — Update campus
- `DELETE /campuses/{id}` — Delete a campus

## Chat

- `GET /chat` — Get all chats
- `POST /chat` [body] — Start new chat
- `PATCH /chat/{guid}` [body] — Update a chat
- `DELETE /chat/{guid}` — Delete a chat

## Checkin

- `POST /checkin/persons` [body] — Create new person and add to group
- `PUT /checkin/persons` [body] — Put existing person into group
- `GET /printers` — Get printers

## Contact Label

- `GET /contactlabels` — Get All Contact Labels
- `POST /contactlabels` [body] — Create new Contact Label
- `GET /contactlabels/{id}` — Get Contact Label
- `PUT /contactlabels/{id}` [body] — Update Contact Label
- `DELETE /contactlabels/{id}` ?dry_run — Delete Contact Label

## DB Fields

- `GET /dbfields` ?categories[],include[] — GET DB Fields
- `POST /dbfields` [body] — Create DB Field
- `GET /dbfields/{fieldId}` — GET DB Field
- `PUT /dbfields/{fieldId}` [body] — Update db field
- `DELETE /dbfields/{fieldId}` — Delete db field
- `GET /dbfields/{fieldId}/options` — Get options for a db field
- `POST /dbfields/{fieldId}/options` [body] — Create db field option
- `GET /dbfields/{fieldId}/options/metadata` — Get metadata for field options
- `PUT /dbfields/{fieldId}/options/{optionId}` [body] — Update db field option
- `DELETE /dbfields/{fieldId}/options/{optionId}` ?dryRun — Delete db field option
- `GET /dbfieldtypes` — Get available field types

## Department

- `GET /departments` — Get all departments

## DomainObjects

- `GET /domainobjects` ?domain_types[]*,domain_identifiers[]* — Get domain objects
- `POST /domainobjects` [body] — Get domain objects

## DynamicGroups

- `GET /dynamicgroups` — get all dynamic groups
- `POST /dynamicgroups/refresh` — refresh all dynamic groups
- `POST /dynamicgroups/{groupId}/refresh` — refresh one dynamic Group
- `PUT /dynamicgroups/{groupId}/ruleset` [body] — Install a rule set for automatic membership
- `DELETE /dynamicgroups/{groupId}/ruleset`
- `PUT /dynamicgroups/{groupId}/status` [body] — get status of dynamic Group

## Email

- `POST /emails/placeholderstatistics` [body] — Get email placeholder statistics
- `POST /emails/preview` [body] — Render an email preview
- `GET /emails/test/{template}` ?language,module — Render a test email template

## EvangelischeTermine

- `DELETE /evangelischetermine` — Delete all synced appointments from Evangelische Termine.
- `GET /evangelischetermine/eventtypes` — Get all event types from Evangelische Termine.
- `POST /evangelischetermine/validatesettings` [body] — Validate the settings for the sync to Evangelische Termine.

## Event

- `GET /events` ?canceled,direction,limit,include,from,to,page — Get all events
- `GET /events/ical` ?personId* — Get iCal roster link
- `POST /events/ical` ?personId* — Create iCal roster link
- `POST /events/send` [body] — Send Mail to Event Participants
- `GET /events/{eventId}` — Get a single event
- `PUT /events/{eventId}` [body] — Update a single event
- `DELETE /events/{eventId}` ?dryRun,sendMail — Delete a single event
- `POST /events/{eventId}/chat` [body] — Start or stop an event chat
- `PUT /events/{eventId}/eventservices` [body] — Update event services (deprecated)
- `PUT /events/{eventId}/eventservices/{serviceId}` [body] — Update event service (deprecated)
- `DELETE /events/{eventId}/eventservices/{serviceId}` [body] — Delete event service (deprecated)
- `GET /events/{eventId}/facts/{factId}` — Read one event fact
- `PUT /events/{eventId}/facts/{factId}` [body] — Create or update event fact
- `DELETE /events/{eventId}/facts/{factId}` ?dry_run — Delete event fact
- `PUT /events/{eventId}/servicerequests` [body] — Update event services
- `PUT /events/{eventId}/servicerequests/{requestId}` [body] — Update service request
- `POST /events/{eventId}/servicerequests/{requestId}/accept` [body] — Accept service request
- `POST /events/{eventId}/servicerequests/{requestId}/decline` [body] — Decline service request
- `POST /events/{eventId}/servicerequests/{requestId}/undo` [body] — Undo service request
- `GET /events/{eventId}/services/{serviceId}/possiblepersons` — Get all possible persons for a service
- `GET /events/{serviceId}/possiblepersonsforservice` — Get all possible persons for a service
- `GET /eventtemplates` — Get all event templates
- `GET /persons/{personId}/events` ?from — Get events that person is involved with
- `GET /persons/{personId}/events/{eventId}/services/{serviceId}/exchangerequests` ?incoming — Get all service exchange requests of a user for a service
- `POST /persons/{personId}/events/{eventId}/services/{serviceId}/exchangerequests` ?incoming [body] — Create a new service exchange request
- `GET /persons/{personId}/events/{eventId}/services/{serviceId}/exchangerequests/candidates` — Get candidates for service exchange request
- `DELETE /persons/{personId}/events/{eventId}/services/{serviceId}/exchangerequests/{requestId}` ?hardDelete — Delete a service exchange request
- `GET /persons/{personId}/exchangerequests` ?personIsRequester — Get all service exchange requests for a user
- `PUT /persons/{personId}/exchangerequests/{requestId}` — Accept a service exchange request
- `DELETE /persons/{personId}/exchangerequests/{requestId}` — Decline a service exchange request

## Fact

- `GET /events/facts` ?from,to,event_id[],fact_id[],page,limit — Get all event facts
- `POST /events/facts/export` ?format [body] — Export event facts
- `GET /events/{eventId}/facts` — Read facts for event
- `GET /facts` — Get all facts
- `POST /facts` [body] — Create new fact
- `GET /facts/{id}` — Get one fact
- `PUT /facts/{id}` [body] — Update fact
- `DELETE /facts/{id}` ?dry_run — Delete fact

## Field

- `GET /fields` — Get all fields (deprecated)

## File

- `GET /files/{domainType}` — Get all files for a domain type
- `GET /files/{domainType}/{domainIdentifier}` — Get all files for a specific domain object
- `POST /files/{domainType}/{domainIdentifier}` [body] — Upload files
- `PATCH /files/{domainType}/{domainIdentifier}` [body] — Update files for a domain object
- `DELETE /files/{domainType}/{domainIdentifier}` — Delete files that are matching the domainType and domainIdentifier
- `POST /files/{domainType}/{domainIdentifier}/link` [body] — Add link
- `GET /files/{fileId}/metadata` — Get Metadata for file (deprecated)
- `PATCH /files/{id}` [body] — Update file metadata by ID
- `DELETE /files/{id}` — Delete a file by ID
- `GET /files/{id}/meta` — Get file metadata by ID
- `GET /images/{fileId}/{hash}` — Get a public image
- `GET /images/{fileId}/{hash}/{queryParams}` — Get a public image with path-encoded parameters
- `PATCH /images/{id}` [body] — Set additional image data
- `PUT /images/{id}/options` [body] — set image-options

## Finance

- `GET /finance/accountclasses` — Get all account classes
- `POST /finance/accountclasses` [body] — Create a new account class
- `GET /finance/accountclasses/{id}` — Get an account class by ID
- `PUT /finance/accountclasses/{id}` [body] — Update an account class
- `DELETE /finance/accountclasses/{id}` ?dry_run — Delete an account class
- `GET /finance/accountgroups` — Get all account groups ordered by id
- `POST /finance/accountgroups` [body] — Create new account group
- `GET /finance/accountgroups/{id}` — Get a account group
- `PUT /finance/accountgroups/{id}` [body] — Update account group
- `DELETE /finance/accountgroups/{id}` — Delete account group
- `GET /finance/accountingperiods` — Get all accounting periods
- `POST /finance/accountingperiods` [body] — Create new accounting period
- `GET /finance/accountingperiods/{id}` — Get a accounting period
- `PUT /finance/accountingperiods/{id}` [body] — Update accounting period
- `DELETE /finance/accountingperiods/{id}` ?dry_run — Delete accounting period
- `DELETE /finance/accountingperiods/{id}/accounts` — Delete accounts for accounting period
- `GET /finance/accountingperiods/{id}/accounts/statements` — Get per-account statement movement statistics
- `GET /finance/accountingperiods/{id}/accounts/{accountId}/movements` ?page,limit,include[],state,query — Get all movements of an account
- `GET /finance/accountingperiods/{id}/accounts/{accountId}/statements`
- `GET /finance/accountingperiods/{id}/accounts/{accountId}/statements/{statementId}/movements` ?page,limit,state,query,include[] — Get all movements of a statement
- `POST /finance/accountingperiods/{id}/accounts/{accountId}/statements/{statementId}/movements/{movementId}` [body] — Update the state of a movement
- `GET /finance/accountingperiods/{id}/bills` — Get bills for accounting period
- `POST /finance/accountingperiods/{id}/statements` [body] — Preview an uploaded bank statement file
- `PUT /finance/accountingperiods/{id}/statements/{statementId}` [body] — Rename a statement
- `DELETE /finance/accountingperiods/{id}/statements/{statementId}` — Delete a statement
- `POST /finance/accountingperiods/{id}/statements/{statementId}/suggestions` — Generate suggestions for a statement
- `DELETE /finance/accountingperiods/{id}/taxrates` — Delete tax rates for accounting period
- `GET /finance/accountingperiods/{id}/userrules`
- `PUT /finance/accountingperiods/{id}/userrules` [body] — TODO 200
- `GET /finance/accounts` ?accounting_period_id*,calculate_balance — Get all accounts ordered by accounting period and number
- `POST /finance/accounts` [body] — Create new account
- `POST /finance/accounts/bulkcreate` — Bulk create accounts
- `GET /finance/accounts/csv` ?accounting_period_id — Your GET endpoint
- `GET /finance/accounts/export` ?accounting_period_id,format — Export accounts for the given accounting period in the specified format
- `POST /finance/accounts/exporttemplate` [body] — TODO 200
- `GET /finance/accounts/{id}` — Get a account
- `PUT /finance/accounts/{id}` [body] — Update account
- `DELETE /finance/accounts/{id}` ?dry_run — Delete account
- `GET /finance/accounttypes` — Get all account types ordered by id
- `POST /finance/accounttypes` [body] — Create new account type
- `GET /finance/accounttypes/{id}` — Get a account type
- `PUT /finance/accounttypes/{id}` [body] — Update account type
- `DELETE /finance/accounttypes/{id}` ?dry_run — Delete account type
- `POST /finance/bills` [body] — Create new bill
- `GET /finance/bills/{id}` — Get a bill
- `PUT /finance/bills/{id}` [body] — Update bill
- `DELETE /finance/bills/{id}` ?dry_run — Delete bill
- `GET /finance/cashdiscounts` — Get all cash discounts ordered by id
- `POST /finance/cashdiscounts` [body] — Create new cash discout
- `GET /finance/cashdiscounts/{id}` — Get a cash discount
- `PUT /finance/cashdiscounts/{id}` [body] — Update cash discount
- `DELETE /finance/cashdiscounts/{id}` ?dry_run — Delete cash discount
- `GET /finance/clients` — Get all clients
- `POST /finance/clients` [body] — Create new client
- `GET /finance/clients/{id}` — Get a client
- `PUT /finance/clients/{id}` [body] — Update client
- `DELETE /finance/clients/{id}` ?dry_run — Delete client
- `GET /finance/costcenters` ?accounting_period_id* — Get all cost centers ordered by accounting period and number ascending
- `POST /finance/costcenters` [body] — Create new cost center
- `POST /finance/costcenters/bulkcreate` [body] — Import many cost centers
- `GET /finance/costcenters/{id}` — Get a cost center
- `PUT /finance/costcenters/{id}` [body] — Update cost center
- `DELETE /finance/costcenters/{id}` ?dry_run — Delete cost center
- `GET /finance/donators` ?accounting_period_id*,order_by,order_direction,page,limit,query — Get all donators including their donation information (e.g. donation amount)
- `GET /finance/donators/receipts` ?accounting_period_id*,mode,cleardoublepage — Get all donators including their donation information (e.g. donation amount)
- `POST /finance/donators/receipts` [body] — Create donation receipts
- `DELETE /finance/donators/receipts` ?accounting_period_id* — Delete all donation receipts
- `GET /finance/donators/{donatorCoupleId}/receipts` ?accounting_period_id*,type — Get existing donation receipt PDFs (cover letter and attachment)
- `POST /finance/donators/{donatorCoupleId}/receipts` [body] — Create donation receipt PDFs (cover letter and attachment)
- `DELETE /finance/donators/{donatorCoupleId}/receipts` ?accounting_period_id* — delete-donation-receipt
- `GET /finance/eubp/health` — Get euBP service health status
- `GET /finance/eubp/submissions` ?client_id — Get all euBP submissions
- `POST /finance/eubp/submissions` [body] — Create new euBP submission
- `GET /finance/eubp/submissions/{id}` — Get euBP submission by ID
- `DELETE /finance/eubp/submissions/{id}` — Delete euBP submission
- `GET /finance/eubp/submissions/{id}/accounts` ?client_id — Get unified accounts for euBP submission
- `PUT /finance/eubp/submissions/{id}/accounts` [body] — Update accounts for euBP submission
- `POST /finance/eubp/submissions/{id}/cancel` — Cancel euBP submission
- `POST /finance/eubp/submissions/{id}/fetch-status` — Fetch status from DRV for euBP submission
- `POST /finance/eubp/submissions/{id}/finish` [body] — Mark euBP submission as finished
- `POST /finance/eubp/submissions/{id}/generate` — Generate euBP export files
- `PUT /finance/eubp/submissions/{id}/periods/{periodId}/accounts` [body] — Update additional accounts for a submission period
- `GET /finance/eubp/submissions/{id}/preview` — Get preview data for euBP submission
- `POST /finance/eubp/submissions/{id}/reopen` [body] — Reopen finished euBP submission
- `POST /finance/eubp/submissions/{id}/send` — Send euBP submission to DRV
- `POST /finance/reports/balance` [body] — Create balance report
- `POST /finance/reports/profit-loss` [body] — Create profit and loss report
- `POST /finance/reports/statement/accounts/{accountId}` [body] — Create account statement report
- `POST /finance/reports/statement/costcenters/{costCenterId}` [body] — Create cost center statement report
- `POST /finance/reports/sum-balance` [body] — Create summed balance report
- `POST /finance/reports/turnover` [body] — Issue new turnover report
- `POST /finance/splittransactions` ?ignoreDonationConstraint [body] — Create new split transaction
- `GET /finance/splittransactions/{id}` ?include[] — Get a split transaction
- `PUT /finance/splittransactions/{id}` ?include[] [body] — Update split transaction, or convert to normal transaction, if only one split child is given,
- `DELETE /finance/splittransactions/{id}` ?include[],dry_run — Delete split transaction
- `POST /finance/splittransactions/{id}/duplicate` [body] — Duplicate split transaction
- `PUT /finance/splittransactions/{id}/storno` [body] — Cancel split transaction
- `GET /finance/taxrates` ?accounting_period_id* — Get all tax rates ordered by id
- `POST /finance/taxrates` [body] — Create new tax rate
- `GET /finance/taxrates/{id}` — Get a tax rate
- `PUT /finance/taxrates/{id}` [body] — Update tax rate
- `DELETE /finance/taxrates/{id}` ?dry_run — Delete tax rate
- `GET /finance/taxtypes` — Get all tax types
- `POST /finance/taxtypes` [body] — Create new tax type
- `GET /finance/taxtypes/{id}` — Get a tax type
- `PUT /finance/taxtypes/{id}` [body] — Update tax type
- `DELETE /finance/taxtypes/{id}` ?dry_run — Delete tax type
- `GET /finance/templates` — Get all finance templates
- `GET /finance/templates/export` ?accounting_period_id* — Epports a finance template based on the masterdata for a given accounting period
- `POST /finance/templates/{id}` ?accounting_period_id* — Apply finance template
- `GET /finance/transactionpurposes` — Get all transaction purposes
- `POST /finance/transactionpurposes` [body] — Create new transaction purpose
- `GET /finance/transactionpurposes/{id}` — Get a transaction purpose
- `PUT /finance/transactionpurposes/{id}` [body] — Update transaction purpose
- `DELETE /finance/transactionpurposes/{id}` ?dry_run — Delete transaction purpose
- `GET /finance/transactions` ?accounting_period_id*,created_pid,cost_center_ids,donator_ids,include_ids,exclude_ids,account_ids,is_donation,is_income,start_date,end_date,is_immutable,exclude_stornos,exclude_paybacks,order_by,order_direction,page,limit,include[] — Get all transactions
- `POST /finance/transactions` ?ignoreDonationConstraint [body] — Create new transaction
- `PATCH /finance/transactions` [body] — Transaction Batch Processing
- `GET /finance/transactions/csv` ?accounting_period_id*,created_pid,cost_center_ids,donator_ids,account_ids,include_ids,exclude_ids,is_donation,is_waiver_of_reimbursement_of_expenses,is_income,start_date,end_date,is_immutable,query,order_by,order_direction,target — Export transactions as CSV (deprecated)
- `GET /finance/transactions/datevexport` ?accounting_period_id*,created_pid,cost_center_ids,donator_ids,account_ids,include_ids,exclude_ids,is_donation,is_waiver_of_reimbursement_of_expenses,is_income,start_date,end_date,is_immutable,query,order_by,order_direction — Export transactions in DATEV format
- `GET /finance/transactions/documentnumberavailable` ?accounting_period_id*,document_number* — Check if a document number is available
- `GET /finance/transactions/export` ?accounting_period_id*,format,created_pid,cost_center_ids,donator_ids,account_ids,include_ids,exclude_ids,is_donation,is_waiver_of_reimbursement_of_expenses,is_income,start_date,end_date,is_immutable,query,order_by,order_direction,target — Export transactions
- `GET /finance/transactions/ids` ?accounting_period_id — Get IDs of all transactions
- `GET /finance/transactions/nextdocumentnumber` ?accounting_period_id* — Get suggestion for next document number
- `GET /finance/transactions/{id}` ?include[] — Get a transaction
- `PUT /finance/transactions/{id}` ?include[] [body] — Update transaction
- `DELETE /finance/transactions/{id}` ?include[],dry_run — Delete transaction
- `POST /finance/transactions/{id}/duplicate` [body] — Duplicate transaction
- `PUT /finance/transactions/{id}/storno` [body] — Cancel transaction

## Follow-Up

- `GET /followups` ?filter,page,limit — Get all followups
- `GET /followups/{followUpId}` — Get follow-up
- `PUT /followups/{followUpId}` [body] — Update follow-up
- `DELETE /followups/{followUpId}` — Delete follow-up
- `POST /followups/{followUpId}/complete` [body] — Complete follow-up
- `POST /followups/{followUpId}/dismiss` — Dismiss follow-up
- `POST /followups/{followUpId}/notes` ?also_apply_to_person [body] — Add Note to follow-up
- `POST /followups/{followUpId}/postpone` [body] — Postpone follow-up
- `POST /followups/{followUpId}/reset` [body] — Reset follow-up
- `GET /groups/{groupId}/followups` ?filter,page,limit — Get follow-ups for group
- `GET /groups/{groupId}/followups/statistics` — Get follow-ups statistics for group
- `POST /persons/{personId}/followups` [body] — Create a follow-up concerning a person
- `GET /persons/{personId}/followups/statistics` — Get follow-up counts for a person

## FurtherLink

- `GET /furtherlinks` — Get further links
- `POST /furtherlinks` [body] — Create further link
- `GET /furtherlinks/{furtherLinkId}` — Get further link.
- `PUT /furtherlinks/{furtherLinkId}` [body] — Update further link
- `DELETE /furtherlinks/{furtherLinkId}`

## General

- `GET /captcha` — Altcha Captcha Challenge
- `POST /captcha` [body] — Altcha Captcha Verification
- `GET /config` ?extended — Get the ChurchTools-Config
- `PUT /config` [body] — Change the ChurchTools-Config
- `GET /csrftoken` — CSRF token for the current user
- `GET /info` — Information about API
- `POST /login` [body] — Login with username
- `POST /login/token` [body] — Create a login token
- `POST /login/totp` [body] — Verify Two Factor Code
- `POST /logout` — Logout
- `POST /markdown/check` [body] — Validate Markdown string
- `POST /markdown/convert` [body] — Convert Markdown to HTML etc.
- `GET /pollfornews` ?domain_types[]*,since*
- `POST /reset-password` [body] — Request password reset
- `GET /search` ?query*,domain_types[] — Global Search
- `POST /simulate` [body] — Start person simulation
- `DELETE /simulate` — Stop person simulation
- `GET /whoami` ?only_allow_authenticated — Currently logged in user.

## Group

- `GET /dynamicgroups/{groupId}/ruleset` — get ruleset
- `GET /dynamicgroups/{groupId}/status` — status of dynamic group
- `GET /group/agegroups` — Get agegroups
- `POST /group/agegroups` [body] — Create agegroup
- `GET /group/agegroups/{ageGroupId}` — Get agegroup
- `PUT /group/agegroups/{ageGroupId}` [body] — Update agegroup
- `DELETE /group/agegroups/{ageGroupId}` ?dryRun — Delete agegroup
- `GET /group/groupcategories` — GET Group Categories
- `POST /group/groupcategories` [body] — Create Group Category
- `GET /group/groupcategories/{groupCategoryId}` — Get Group Category
- `PUT /group/groupcategories/{groupCategoryId}` [body] — Update Group Category
- `DELETE /group/groupcategories/{groupCategoryId}` ?dryRun
- `GET /group/grouptypes` — Get all group types
- `POST /group/grouptypes` [body] — Create group type
- `GET /group/grouptypes/{groupTypeId}` — Get grouptype
- `PUT /group/grouptypes/{groupTypeId}` [body] — Update GroupType
- `DELETE /group/grouptypes/{groupTypeId}` ?dryRun — Delete grouptype
- `GET /group/meetingtemplates` — Get group meeting templates
- `POST /group/meetingtemplates` [body] — Create a group meeting template
- `GET /group/meetingtemplates/{meetingTemplateId}` — Get meeting template by id
- `PUT /group/meetingtemplates/{meetingTemplateId}` [body] — Update group meeting template
- `DELETE /group/meetingtemplates/{meetingTemplateId}` ?dryRun — Delete group meeting template
- `GET /group/memberstatus` — Get all group member statuses
- `GET /group/roles` ?responseFormat — Get roles
- `POST /group/roles` [body] — Create Role
- `GET /group/roles/{roleId}` — Get role
- `PUT /group/roles/{roleId}` [body] — Update Role
- `DELETE /group/roles/{roleId}` ?dryRun — Delete role
- `GET /group/targetgroups` — Get target groups
- `POST /group/targetgroups` [body]
- `GET /group/targetgroups/{targetGroupId}` — Get target group
- `PUT /group/targetgroups/{targetGroupId}` — Update target group
- `DELETE /group/targetgroups/{targetGroupId}` ?dryRun — delete target group
- `GET /groups` ?limit,page,ids[],parent_id,child_id,campus_ids[],agegroup_ids[],group_status_ids[],group_category_ids[],target_group_ids[],weekdays[],group_type_ids[],tag_ids[],is_open_for_members,without_my_groups,only_my_groups,has_meeting_place,allow_posts,has_posts,has_active_chat,query,visibility,order_fields,order_directions,include[] — Get all groups
- `POST /groups` [body] — Create Group
- `POST /groups/export` ?format,type [body] — Export groups
- `GET /groups/grouped` ?group_by*,limit — Get grouped groups
- `GET /groups/hierarchies` ?limit,page,ids[],campus_ids[],agegroup_ids[],group_status_ids[],group_category_ids[],target_group_ids[],weekdays[],group_type_ids[],tag_ids[],is_open_for_members,without_my_groups,only_my_groups,has_meeting_place,allow_posts,has_posts,has_active_chat,query,visibility — Get all group hierarchies
- `GET /groups/ids` ?limit,page,ids[],parent_id,child_id,campus_ids[],agegroup_ids[],group_status_ids[],group_category_ids[],target_group_ids[],weekdays[],group_type_ids[],tag_ids[],is_open_for_members,without_my_groups,only_my_groups,has_meeting_place,allow_posts,has_posts,has_active_chat,query,visibility — Get all group ids
- `GET /groups/members` ?ids[],with_deleted — Get all group members
- `GET /groups/{groupId}` ?include[] — Get a group
- `PATCH /groups/{groupId}` ?skip_my_posts_reducing_visibility,deactivate_routines_on_status_finished [body] — Update Group
- `DELETE /groups/{groupId}` ?dry_run — Delete a group
- `POST /groups/{groupId}/chat` [body] — Start or stop an event chat
- `POST /groups/{groupId}/checkin/{personId}` [body] — Checkin a person to a group
- `GET /groups/{groupId}/children` ?limit,page,ids[],campus_ids[],agegroup_ids[],group_status_ids[],group_category_ids[],target_group_ids[],weekdays[],group_type_ids[],tag_ids[],is_open_for_members,without_my_groups,only_my_groups,has_meeting_place,allow_posts,has_posts,has_active_chat,query,visibility — Get child groups
- `GET /groups/{groupId}/documents/{htmlTemplateId}`
- `GET /groups/{groupId}/documenttemplates`
- `POST /groups/{groupId}/duplicate` ?newName*,copyMembers,copyPermissions,copyRoutines
- `GET /groups/{groupId}/grouphomepage` — Get the group homepage information for the specified group
- `PUT /groups/{groupId}/grouphomepage` [body] — Update the group homepage information for the specified group
- `DELETE /groups/{groupId}/grouphomepage` — Delete the group homepage information for the specified group
- `POST /groups/{groupId}/grouptype` [body]
- `GET /groups/{groupId}/meetings` ?is_canceled,is_completed,direction,from,to,page,limit,include — Get all group meetings for a specific group
- `POST /groups/{groupId}/meetings` [body] — Create a group meeting
- `GET /groups/{groupId}/meetings/export` ?format,type,is_canceled,is_completed,from,to,direction,limit,page
- `GET /groups/{groupId}/meetings/{meetingId}` — Get group meeting
- `PUT /groups/{groupId}/meetings/{meetingId}` [body]
- `DELETE /groups/{groupId}/meetings/{meetingId}`
- `GET /groups/{groupId}/meetings/{meetingId}/members` — Get Group Meeting Members
- `POST /groups/{groupId}/meetings/{meetingId}/members/missing` [body]
- `POST /groups/{groupId}/meetings/{meetingId}/members/reset` — Reset group meeting status for members
- `DELETE /groups/{groupId}/meetings/{meetingId}/members/{memberId}` [body] — Revoke checkin
- `GET /groups/{groupId}/memberfields` — Get Group member fields
- `POST /groups/{groupId}/memberfields/group` [body] — Create group member field
- `PUT /groups/{groupId}/memberfields/group/{groupMemberFieldId}` [body] — Update group member field
- `PATCH /groups/{groupId}/memberfields/group/{groupMemberFieldId}` [body] — Partially update group member field
- `DELETE /groups/{groupId}/memberfields/group/{groupMemberFieldId}` — Delete group member field
- `GET /groups/{groupId}/memberids` ?role_ids[],person_id[],group_member_statuses[],allowed_chat_users_only,allowed_chat_writers_only,query,comment,member_start_date_after,member_start_date_before — Get all member IDs of a group
- `GET /groups/{groupId}/members` ?page,limit,role_ids[],person_id[],group_member_statuses[],allowed_chat_users_only,allowed_chat_writers_only,query,comment,member_start_date_after,member_start_date_before,orderFields[],orderDirections[],personFields[],include — Get all group members
- `GET /groups/{groupId}/members/export` ?format,type — TODO 200 - Export group members
- `POST /groups/{groupId}/members/export` ?format,type [body] — TODO 200 - Export group members with configuration
- `GET /groups/{groupId}/members/history` — Export Groupmebers
- `GET /groups/{groupId}/members/statistics` ?group_type_role_ids[]*,personFields[],groupMemberFields[] — Get statistics for group members
- `GET /groups/{groupId}/members/{memberId}/documents/{htmlTemplateId}`
- `GET /groups/{groupId}/members/{personId}` — Get group member
- `PUT /groups/{groupId}/members/{personId}` [body] — Create a group member. For updating a member use PATCH.
- `PATCH /groups/{groupId}/members/{personId}` [body] — Update a group member. For creating a member use PUT.
- `DELETE /groups/{groupId}/members/{personId}` — Delete group member
- `GET /groups/{groupId}/members/{personId}/followups` ?filter,page,limit — Get follow-ups for group member
- `POST /groups/{groupId}/members/{personId}/followups` [body]
- `GET /groups/{groupId}/members/{personId}/followups/statistics` — Get follow-ups statistics for group member
- `GET /groups/{groupId}/newsletter-integrations` — Get newsletter mappings for a group
- `POST /groups/{groupId}/newsletter-integrations` [body] — Create newsletter mapping for a group
- `DELETE /groups/{groupId}/newsletter-integrations/{provider}/{listId}` — Delete newsletter mapping for a group
- `POST /groups/{groupId}/newsletter-integrations/{provider}/{listId}/resend-optins` [body] — Resend outstanding newsletter opt-ins
- `GET /groups/{groupId}/optins` — Get Opt In status of group members
- `GET /groups/{groupId}/parents` ?limit,page,ids[],campus_ids[],agegroup_ids[],group_status_ids[],group_category_ids[],target_group_ids[],weekdays[],group_type_ids[],tag_ids[],is_open_for_members,without_my_groups,only_my_groups,has_meeting_place,allow_posts,has_posts,has_active_chat,query,visibility — Get child groups
- `PUT /groups/{groupId}/parents/{parentGroupId}` — Add Parent Group
- `DELETE /groups/{groupId}/parents/{parentGroupId}` — Delete Parent Group connection
- `GET /groups/{groupId}/poststatistics` — Your GET endpoint
- `GET /groups/{groupId}/qrcodecheckin`
- `GET /groups/{groupId}/qrcodecheckin/{personId}`
- `GET /groups/{groupId}/qrcodecheckin/{personId}/pdf` — Get link to QR-Code for CheckIn PDF
- `POST /groups/{groupId}/qrcodecheckin/{personId}/send` — Send QR-Code for CheckIn via email
- `GET /groups/{groupId}/roles` — Get all roles for this group
- `PATCH /groups/{groupId}/roles/{roleId}` [body] — save role
- `GET /groups/{groupId}/statistics` — Fetch facts about group
- `GET /groups/{groupId}/wiki/categories/pages` ?limit — Get wiki categories and wiki pages for a group
- `GET /newsletter-integrations` — Get newsletter integration options
- `GET /persons/{personId}/groups` ?show_overdue_groups,show_inactive_groups,show_to_delete_memberships,show_requested_or_waiting_memberships — Get all groups a member is in
- `POST /publicgroups/{groupId}/mailToLeaders` [body] — Send a Mail to Public Group Leaders
- `POST /publicgroups/{groupId}/signup` [body] — Send a Sign Up Form to Get Signed Up into a Public Group
- `GET /publicgroups/{groupId}/{hash}` — Public information of group

## GroupHomepage

- `GET /grouphomepages` — Get all enabled group homepages
- `GET /grouphomepages/{hash}` ?depth — Get a public group homepage by hash
- `GET /publicgroups/signup/confirm/{confirmationToken}` — Show the deferred public group signup confirmation page
- `POST /publicgroups/signup/confirm/{confirmationToken}` [body] — Confirm a deferred public group signup
- `GET /publicgroups/{groupId}`
- `GET /publicgroups/{groupId}/form` ?token*,personId* — Get a Group Sign Up Form
- `GET /publicgroups/{groupId}/possiblerequesters` ?token* — Your GET endpoint
- `GET /publicgroups/{groupId}/signoutdata`
- `POST /publicgroups/{groupId}/token` [body] — Issue new sign up token.

## HtmlTemplate

- `GET /htmltemplates` ?domain_type*,onlyOwn — Get HTML templates of one template type
- `POST /htmltemplates` [body] — Create HTML template
- `GET /htmltemplates/{templateId}` — Get specific HTML template
- `PATCH /htmltemplates/{templateId}` [body] — Update HTML template
- `DELETE /htmltemplates/{templateId}` ?dryRun* — Delete HTML template
- `GET /htmltemplates/{templateId}/export` — Export specific HTML template
- `GET /htmltemplates/{templateId}/html` — Get HTML content of a specific HTML template
- `GET /htmltemplates/{templateId}/mjml` — Get MJML content of a specific HTML template
- `POST /htmltemplates/{templateId}/uploadassets` [body] — Upload image assets for an HTML template

## Job

- `GET /jobs` ?status,identifier,name,domain_ids[],created_start_date,created_end_date,modified_start_date,modified_end_date — Your GET endpoint

## Language

- `GET /languages` ?only_active — Get all languages

## MasterData

- `GET /event/masterdata` — Fetch MasterData for Module "Event"
- `GET /finance/masterdata` ?accounting_period_id* — Get a master data for finance module
- `GET /masterdata/person` — Fetch all master data for the module "People & Groups" (deprecated)
- `GET /person/masterdata` — Get People & Groups reference catalogs
- `GET /pr/masterdata` — Get public relations master data

## Note

- `GET /notes/{domainType}/{domainId}`
- `POST /notes/{domainType}/{domainId}` [body]
- `PUT /notes/{domainType}/{domainId}/{noteId}` [body]
- `DELETE /notes/{domainType}/{domainId}/{noteId}`
- `DELETE /notes/{noteId}`

## Permission

- `GET /permissions/definitions` ?scope — List permission definitions
- `GET /permissions/global` — All Permissions for the Current User
- `GET /permissions/global/auths/{authId}/assignment-summary` ?data_id — Summarize assignments of a global permission
- `GET /permissions/global/auths/{authId}/persons` ?data_id,page,limit,include — List Persons with a Global Permission
- `GET /permissions/global/person-summary` — Summarize Persons with Global Permissions
- `GET /permissions/internal/events/{eventId}` — Lookup event-related internal permissions
- `GET /permissions/internal/groups` — Your GET endpoint
- `GET /permissions/internal/groups/{groupId}` — Lookup Group-Related Group Internal Permissions
- `GET /permissions/internal/groups/{groupId}/auths/{authId}/persons` ?data_id — List Persons with a Group-Internal Permission
- `GET /permissions/internal/persons/{personId}` — Lookup Person-Related Group Internal Permissions
- `GET /permissions/locked` — List locked permissions
- `PUT /permissions/locked` [body] — Update locked permissions
- `GET /permissions/origins/global/persons/{personId}` — Explain Global Permissions of a Person
- `GET /permissions/origins/internal/persons/{personId}` ?group_ids[] — Explain Group Internal Permissions of a Person
- `GET /permissions/{domainType}` — List permissions for a domain type
- `GET /permissions/{domainType}/{domainId}` — List permissions for a domain object
- `PUT /permissions/{domainType}/{domainId}` [body] — Save a raw permission assignment
- `DELETE /permissions/{domainType}/{domainId}` [body] — Delete a raw permission assignment

## Person

- `POST /labels` [body] — Create an address-label PDF
- `POST /labels/totals` [body] — Count address labels
- `POST /notifications/test` — Send a test push notification to my devices
- `GET /person/commentviewers` — List person-comment visibility categories
- `POST /person/commentviewers` [body] — Create a person-comment visibility category
- `GET /person/commentviewers/{id}` — Get a person-comment visibility category
- `PUT /person/commentviewers/{id}` [body] — Update a person-comment visibility category
- `DELETE /person/commentviewers/{id}` ?dry_run — Delete a person-comment visibility category
- `GET /person/growpaths` — List growth-path stages
- `POST /person/growpaths` [body] — Create a growth-path stage
- `GET /person/growpaths/{id}` — Get a growth-path stage
- `PUT /person/growpaths/{id}` [body] — Update a growth-path stage
- `DELETE /person/growpaths/{id}` ?dryRun — Delete a growth-path stage
- `GET /person/sexes` — Get all sexes
- `POST /person/sexes` [body] — Create sex
- `GET /person/sexes/{id}` — Get sex
- `PUT /person/sexes/{id}` [body] — Update a sex entry
- `DELETE /person/sexes/{id}` ?dry_run — Delete sex
- `GET /persons` ?ids[],status_ids[],campus_ids[],birthday_before,birthday_after,is_archived,is_account_locked,is_system_user,firstName,nickName,lastName,query,email,email-exact,page,limit,include — Get all persons
- `POST /persons` ?force,without_privacy_policy_agreement [body] — Create new person
- `GET /persons/birthdays` ?start_date,end_date,direction,page,limit,campus_ids[],group_ids[],my_groups,status_ids[] — Fetch Birthdays
- `GET /persons/duplicates` ?reset_cache — get potential duplicates of persons
- `POST /persons/properties` [body] — Retrieve person account properties
- `GET /persons/relationships` — Get all relationships for all persons
- `GET /persons/{personId}` — Get a person by ID or GUID
- `PATCH /persons/{personId}` [body] — Updates a person
- `DELETE /persons/{personId}` — Delete person
- `POST /persons/{personId}/archive` [body]
- `PUT /persons/{personId}/confidentialityagreement` — Accept the current person's confidentiality agreement
- `DELETE /persons/{personId}/confidentialityagreement` — Revoke a person's confidentiality agreement
- `GET /persons/{personId}/devices` — Get all registered devices for person
- `GET /persons/{personId}/devices/{deviceId}` — Get specified device
- `PUT /persons/{personId}/devices/{deviceId}` [body] — Create or update new device for person
- `DELETE /persons/{personId}/devices/{deviceId}` — Delete device for person
- `GET /persons/{personId}/external-logins` — Get linked external login providers
- `DELETE /persons/{personId}/external-logins/{externalLoginId}` — Unlink an external login provider from a person
- `GET /persons/{personId}/followups` ?filter[],page,limit — Get a person's follow-ups
- `GET /persons/{personId}/information` — Generate a personal data sheet PDF
- `POST /persons/{personId}/invite` — Invite Person to ChurchTools
- `GET /persons/{personId}/loginstring` — Create a one-time login string for the current person
- `GET /persons/{personId}/logintoken` — Get or create the current person’s login token
- `DELETE /persons/{personId}/logintoken` — Revoke the current person’s login token
- `GET /persons/{personId}/merge/{duplicateId}` — Get information to compare two person records in order to prepare a merge
- `PATCH /persons/{personId}/merge/{duplicateId}` [body] — Merge two person records
- `GET /persons/{personId}/openmeetingrequests` — Get my unanswered meeting invitations
- `PUT /persons/{personId}/password` [body] — Change the password for the active account
- `GET /persons/{personId}/posts` ?filter[],limit,before,last_post_indentifier,after — Returns the posts authored by a person
- `GET /persons/{personId}/privacypolicy` — Get privacy-consent information
- `PUT /persons/{personId}/privacypolicy` [body] — Record privacy consent
- `DELETE /persons/{personId}/privacypolicy` — Revoke privacy consent
- `GET /persons/{personId}/relationships` — Get all relationships linked to this person
- `POST /persons/{personId}/relationships` [body] — Create new relationship for person
- `DELETE /persons/{personId}/relationships/{relationshipId}` — Delete specified relationship
- `GET /persons/{personId}/servicerequests` ?only_future,getAllInFuture — Get all service requests for a person
- `GET /persons/{personId}/servicerequests/{requestId}` — Get a specific service request for a person
- `PUT /persons/{personId}/servicerequests/{requestId}` [body] — Update a service assignment
- `DELETE /persons/{personId}/servicerequests/{requestId}` ?comment — Decline a service request for a person
- `POST /persons/{personId}/servicerequests/{requestId}/undo` — Undo last service request action
- `GET /persons/{personId}/settings` — Get all person settings
- `GET /persons/{personId}/settings/twofactor` — Get the person’s two-factor activation setting
- `POST /persons/{personId}/settings/twofactor` [body] — Initialize an authenticator for the current person
- `PUT /persons/{personId}/settings/twofactor` — Activate the current person’s initialized authenticator
- `DELETE /persons/{personId}/settings/twofactor` — Deactivate the current person’s authenticator
- `GET /persons/{personId}/settings/twofactor/force` — Get the person’s explicit two-factor requirement
- `PUT /persons/{personId}/settings/twofactor/force` [body] — Set the person’s explicit two-factor requirement
- `GET /persons/{personId}/settings/{module}` — Get all person settings of a module
- `GET /persons/{personId}/settings/{module}/{attribute}` — Get person setting
- `PUT /persons/{personId}/settings/{module}/{attribute}` [body] — Create/Update person setting
- `DELETE /persons/{personId}/settings/{module}/{attribute}` — Delete a person setting
- `POST /twofactor/totp` [body] — Verify an authenticator code during enrollment

## Placeholder

- `GET /placeholders/email` — Get email placeholders
- `GET /placeholders/group/{id}` — Get group placeholders

## Post

- `GET /externalposts` ?before,last_post_indentifier,after,external_group_guid[],external_instance_guid[],include[],limit
- `GET /externalposts/instances/{instanceGuid}/channels/{channelGuid}/posts/{postGuid}`
- `GET /post/groups`
- `GET /post/hidden`
- `DELETE /post/hidden/{domainType}/{domainId}`
- `GET /post/linkings` ?post_ids[]
- `GET /post/reports` ?domain_type,domain_id,status
- `POST /post/reports` [body]
- `PUT /post/reports/answer` [body]
- `GET /post/search` ?query,order_by,order_direction,before,after,campus_ids[],actor_ids[],group_visibility,post_visibility,group_ids[],include,only_my_groups
- `GET /posts` ?before,last_post_identifier,after,campus_id,campus_ids[],actor_ids[],group_visibility,post_visibility,group_ids[],include[],limit,only_my_groups
- `POST /posts` [body]
- `GET /posts/{postId}` ?include
- `PATCH /posts/{postId}` [body]
- `DELETE /posts/{postId}` ?dryRun*
- `GET /posts/{postId}/comments`
- `POST /posts/{postId}/comments` [body]
- `DELETE /posts/{postId}/comments/{commentId}`
- `GET /posts/{postId}/comments/{commentId}/reactions`
- `PUT /posts/{postId}/comments/{commentId}/reactions` [body]
- `DELETE /posts/{postId}/comments/{commentId}/reactions/{emoji}`
- `PUT /posts/{postId}/expire`
- `PUT /posts/{postId}/hidden/{domainType}`
- `GET /posts/{postId}/reactions`
- `PUT /posts/{postId}/reactions/{emoji}/persons/{personId}`
- `DELETE /posts/{postId}/reactions/{emoji}/persons/{personId}`

## Profile

- `GET /profiles` — Get all profiles
- `PUT /profiles/campuses/{id}` [body] — Update a campus profile
- `GET /profiles/church` — Get a profile
- `PUT /profiles/church` [body] — Update the church profile

## Queue

- `POST /queues/{queue}` — Start Worker For Queue
- `GET /queues/{queue}/jobgroups/{jobGroup}` — Status Information About Job Groups in Queue

## Relationship Type

- `GET /person/relationshiptypes` — Get All Relationship Types
- `POST /person/relationshiptypes` [body] — Create new Relationship Type
- `GET /person/relationshiptypes/{id}` — Get Relationship Type
- `PUT /person/relationshiptypes/{id}` [body] — Update Relationship Type
- `DELETE /person/relationshiptypes/{id}` ?dryRun — Delete Relationship Type

## Resource

- `GET /bookings` ?include[],resource_ids[]*,query,person_id,status_ids[],from,to — Your GET endpoint
- `POST /bookings` [body] — Create new booking
- `POST /bookings/conflicts` [body] — Determine booking conflicts
- `GET /bookings/{bookingId}` — Get booking
- `POST /bookings/{bookingId}` [body] — Splits a booking into two bookings. The original booking is splitted and a new booking is created with the data from the request.
- `PUT /bookings/{bookingId}` [body] — Update booking
- `DELETE /bookings/{bookingId}` — Delete booking
- `POST /bookings/{bookingId}/conflicts` [body] — Determine booking conflicts
- `PUT /bookings/{bookingId}/{answer}` — Update status of booking
- `GET /resource/masterdata` — Your GET endpoint
- `GET /resources/{resourceId}/statistics` — Get resource

## Routine

- `GET /groups/{groupId}/members/routines` — All membership routines for group
- `PUT /groups/{groupId}/members/routines/{roleId}/{groupMemberStatus}` [body] — Update membership routine
- `DELETE /groups/{groupId}/members/routines/{roleId}/{groupMemberStatus}` — Delete membership routine

## Service & Service Groups

- `GET /servicegroups`
- `POST /servicegroups` [body] — Create a service group
- `GET /servicegroups/{serviceGroupId}` — Get a service group by ID
- `PUT /servicegroups/{serviceGroupId}` [body] — Update service group
- `DELETE /servicegroups/{serviceGroupId}` — Delete service group
- `GET /services` — Get all services
- `POST /services` [body] — Create a service
- `GET /services/{serviceId}` — Get service
- `PUT /services/{serviceId}` [body] — Update service
- `DELETE /services/{serviceId}` — Delete service

## Song

- `GET /song/categories` — Get all song categories
- `POST /song/categories` [body] — Create a song category
- `GET /song/categories/{songCategoryId}` — Get a song category by ID
- `PUT /song/categories/{songCategoryId}` [body] — Update song category
- `DELETE /song/categories/{songCategoryId}` — Delete song category
- `GET /song/sources` — Get all song sources
- `POST /song/sources` [body] — Create a song source
- `GET /song/sources/{songSourceId}` — Get song source by ID
- `PUT /song/sources/{songSourceId}` [body] — Update song source
- `DELETE /song/sources/{songSourceId}` — Delete song source
- `GET /songs` ?song_category_ids[],ids[],practice,key_of_arrangement,name,query,include,page,limit — Get all songs
- `POST /songs` [body] — Create a new song
- `GET /songs/{songId}` ?include — Get song
- `PUT /songs/{songId}` [body] — Update song
- `DELETE /songs/{songId}` — Delete song
- `GET /songs/{songId}/arrangements` — Get arrangements of song
- `POST /songs/{songId}/arrangements` [body] — Create new arrangement for song
- `GET /songs/{songId}/arrangements/{arrangementId}` — Get arrangement of song
- `PUT /songs/{songId}/arrangements/{arrangementId}` [body] — Update arrangement of song
- `DELETE /songs/{songId}/arrangements/{arrangementId}` — Delete arrangement
- `PATCH /songs/{songId}/arrangements/{arrangementId}/default` — Make arrangement the default

## Status

- `GET /statuses` — Get all statuses
- `POST /statuses` [body] — Save new status
- `GET /statuses/{id}` — Get a specific status
- `PUT /statuses/{id}` [body] — Update status
- `DELETE /statuses/{id}` — Delete a status

## Subscription

- `GET /subscriptions/{personId}`
- `GET /subscriptions/{personId}/{subject}`
- `GET /subscriptions/{personId}/{subject}/{subjectIdentifier}`
- `PUT /subscriptions/{personId}/{subject}/{subjectIdentifier}`

## Sync

- `GET /sync/adapters` — GET Sync Adapters
- `POST /sync/adapters` [body] — Create new sync adapter
- `GET /sync/adapters/{adapterName}/proxy/{uri}` — Proxy request to sync adapter
- `GET /sync/adapters/{id}` — Get a sync adapter
- `PUT /sync/adapters/{id}` [body] — Update sync adapter
- `DELETE /sync/adapters/{id}` — Delete sync adapter
- `GET /sync/conflicts` ?types[],domain_types[],source_ids[] — Fetch all conflicts
- `POST /sync/conflicts` [body] — Save new detected conflict
- `GET /sync/conflicts/{id}` — Fetch One Conflict
- `PUT /sync/conflicts/{id}` [body] — Update Conflict
- `DELETE /sync/conflicts/{id}` — Delete Conflict
- `GET /sync/entitymappings` ?domain_type,domain_id,source_id,scope — Fetch all registered mappings
- `POST /sync/entitymappings` [body] — Create new mapping
- `GET /sync/entitymappings/{id}` — Get One Entity Mapping
- `PUT /sync/entitymappings/{id}` [body] — Update or Create Mapping
- `DELETE /sync/entitymappings/{id}` — Delete Mapping from Database.
- `GET /sync/executions` ?es_ids[],job_ids[],start_date,end_date,statuses,page,limit,is_dry_run — Statistical Information about Sync Executions
- `GET /sync/externalsystems` — GET External Systems
- `POST /sync/externalsystems` [body] — Create external system
- `GET /sync/externalsystems/{externalSystemId}` — GET an external system by id
- `PUT /sync/externalsystems/{externalSystemId}` [body] — Update external system
- `DELETE /sync/externalsystems/{externalSystemId}` — DELETE external system
- `GET /sync/externalsystems/{externalSystemId}/fieldmappings/{domainType}` — Get Mapping for Domain Type
- `PUT /sync/externalsystems/{externalSystemId}/fieldmappings/{domainType}` [body] — Save Mapping for Domain Type
- `DELETE /sync/externalsystems/{externalSystemId}/fieldmappings/{domainType}` — Delete Mapping for Domain Type
- `GET /sync/externalsystems/{externalSystemId}/fieldmappings/{domainType}/nosuggestions` — Get fields for which no suggestions should be shown
- `GET /sync/externalsystems/{externalSystemId}/jobconfigs` — GET Job configurations
- `POST /sync/externalsystems/{externalSystemId}/jobconfigs` [body] — Create job configuration
- `GET /sync/externalsystems/{externalSystemId}/jobconfigs/{jobId}` — Your Job Configuration
- `PUT /sync/externalsystems/{externalSystemId}/jobconfigs/{jobId}` [body] — Update job configuration
- `DELETE /sync/externalsystems/{externalSystemId}/jobconfigs/{jobId}` — Delete job config
- `GET /sync/externalsystems/{externalSystemId}/jobconfigs/{jobId}/filter` — Fetch all entity filters for this job
- `PUT /sync/externalsystems/{externalSystemId}/jobconfigs/{jobId}/filter` [body] — Save entity filters
- `DELETE /sync/externalsystems/{externalSystemId}/jobconfigs/{jobId}/filter` — Delete all filter entities
- `GET /sync/externalsystems/{externalSystemId}/jobconfigs/{jobId}/properties` — Fetch all Properties for This Job
- `PUT /sync/externalsystems/{externalSystemId}/jobconfigs/{jobId}/properties` [body] — Save Properties, Which Should Be Synced
- `DELETE /sync/externalsystems/{externalSystemId}/jobconfigs/{jobId}/properties` — Delete all Properties for This Job
- `POST /sync/externalsystems/{externalSystemId}/jobconfigs/{jobId}/start` [body] — Start Execution
- `POST /sync/externalsystems/{externalSystemId}/test` — Test the external system
- `GET /sync/jobconfigs` ?external_system_ids[] — Your GET endpoint
- `GET /sync/logs` ?page,limit,es_ids[],job_ids[],start_date,end_date,types,query,levels,is_dry_run — Get Sync Logs
- `POST /sync/logs` [body] — Save Sync Logs

## Tag

- `GET /tags/{domainType}` — Get tags for domain type
- `POST /tags/{domainType}` [body] — Create new tag
- `GET /tags/{domainType}/{domainId}` — Get tags for domain object
- `POST /tags/{domainType}/{domainId}` [body] — Add tag to domain object
- `PUT /tags/{domainType}/{domainId}/{tagId}` — Add tag to domain object
- `DELETE /tags/{domainType}/{domainId}/{tagId}` — Remove tag from domain object
- `GET /tags/{tagId}` — Get tag
- `PUT /tags/{tagId}` [body] — Get tag
- `DELETE /tags/{tagId}` — Delete tag

## Translation

- `GET /translations` ?updated_by_church,needs_check — Get all translations
- `PUT /translations/{keyId}` [body] — Delete translation key
- `DELETE /translations/{keyId}` — Delete translation key
- `DELETE /translations/{keyId}/languages/{languageId}` — Delete translation language for key

## Widgets

- `GET /startpage` — Widgets and data for startpage
- `GET /widgets/blog`
- `GET /widgets/rss`

## Wiki

- `GET /wiki/categories` — Get all wiki categories
- `POST /wiki/categories` [body] — Create a new wiki category
- `PUT /wiki/categories/{wikiCategoryId}` [body] — Update a wiki category
- `DELETE /wiki/categories/{wikiCategoryId}` — Delete a wiki category
- `GET /wiki/categories/{wikiCategoryId}/pages` — List wiki pages in a category
- `POST /wiki/categories/{wikiCategoryId}/pages` [body] — Create a wiki page
- `GET /wiki/categories/{wikiCategoryId}/pages/{identifier}` ?version — Get a wiki page
- `PATCH /wiki/categories/{wikiCategoryId}/pages/{identifier}` [body] — Update a wiki page
- `DELETE /wiki/categories/{wikiCategoryId}/pages/{identifier}` — Delete a wiki page
- `GET /wiki/categories/{wikiCategoryId}/pages/{identifier}/versions` — List all versions of a wiki page
- `GET /wiki/categories/{wikiCategoryId}/pages/{identifier}/versions/{version}` — Get a specific version of a wiki page
- `GET /wiki/pages` ?page,limit,query,wiki_category_ids[],order_fields[],order_directions[],include[],preview_length — List wiki pages
- `GET /wiki/search` ?query*,wiki_category_ids[] — Full-text search across wiki pages

## Hidden

- `POST /actions` [body] — Get filtered actions
- `GET /calendars/{calendarId}/appointments/{appointmentId}/ical` — Export an appointment as iCal file
- `POST /churchquery/debug/export` ?type [body] — Export result of ChurchQuery
- `GET /churchquery/metadata` ?entity_to_search_for,exclude_field_types[] — Get masterdata for ChurchQuery
- `GET /externallogins` — Get all resources
- `POST /externallogins` [body] — Create new resource
- `GET /externallogins/oidc/callback` ?state*,code,error — Complete OIDC login through the stable callback
- `POST /externallogins/saml/metadata/parse` [body] — Parse SAML IdP metadata
- `GET /externallogins/{externalLoginId}` — Get resource
- `PUT /externallogins/{externalLoginId}` [body] — Update external login
- `DELETE /externallogins/{externalLoginId}` — Delete external login
- `POST /externallogins/{externalLoginId}/link` [body] — Verify and link an external identity
- `POST /externallogins/{externalLoginId}/link/create-person` [body] — Create a person for an external identity
- `GET /externallogins/{externalLoginId}/oidc/callback` ?state*,code,error — Complete OIDC login
- `GET /externallogins/{externalLoginId}/oidc/start` ?redirect — Start OIDC login
- `POST /externallogins/{externalLoginId}/oidc/test` [body] — Start OIDC login test
- `GET /externallogins/{externalLoginId}/oidc/test/{state}` — Get OIDC login test result
- `POST /externallogins/{externalLoginId}/saml/test` [body] — Start SAML login test
- `GET /externallogins/{externalLoginId}/saml/test/{state}` — Get SAML login test result
- `POST /featureusage` [body]
- `PATCH /finance/accountingperiods/{id}/accounts/{accountId}/statements/{statementId}/movements/{movementId}/suggestions` — TODO 200
- `GET /finance/costcenters/export` — TODO 200
- `POST /finance/transactions/bulkcreate` — TODO 200
- `GET /finance/transactions/summary` ?accounting_period_id*,created_pid,cost_center_ids,donator_ids,include_ids,exclude_ids,account_ids,is_donation,is_income,start_date,end_date,is_immutable — TODO 200
- `PUT /groups/{groupId}/memberfields/person/{fieldId}` — TODO 200
- `DELETE /groups/{groupId}/memberfields/person/{fieldId}` — TODO 200
- `GET /groups/{groupId}/memberpreview` — TODO 200
- `GET /history` ?domain_types[]*,domain_identifiers[]*,action,query,from,to,actor_id,origin,page,limit — Get History
- `POST /jobs/{id}/logs` — TODO 200
- `PUT /jobs/{id}/status` — TODO 200
- `GET /license/fetch` — Fetch license information
- `POST /login/twofactor/setup` [body] — Initialize forced two-factor setup during login
- `POST /login/twofactor/setup/activate` [body] — Activate forced two-factor setup during login
- `GET /menu` — Get the CT-Menu
- `POST /nps` [body] — Save NPS score
- `GET /oauthclients`
- `POST /oauthclients` [body]
- `PUT /oauthclients/{identifier}` [body]
- `DELETE /oauthclients/{identifier}`
- `POST /persons/export` — TODO 200
- `GET /persons/search_old` — TODO 200 (deprecated)
- `GET /persons/{personId}/events/{eventId}/services` — TODO 200
- `GET /persons/{personId}/poststatistics` — Returns the post statistics for a person
- `GET /profiles/slugcheck/{slug}` ?guid — Check if a finder slug is free
- `GET /registrationconfig/{id}`
- `PATCH /registrationconfig/{id}`
- `POST /registrations`
- `DELETE /registrations/{registrationGuid}`
- `POST /registrations/{registrationGuid}/confirm` ?token*
- `POST /registrations/{registrationGuid}/convert` ?token* [body]
- `POST /registrations/{registrationGuid}/resend`
- `GET /resources` — Get all resources
- `POST /resources` [body] — Create new resource
- `GET /resources/{resourceId}` — Get resource
- `PUT /resources/{resourceId}` [body] — Update resource
- `DELETE /resources/{resourceId}` — Delete resource
- `GET /resourcetypes` — Get resource types
- `POST /resourcetypes` [body] — Create resource type
- `GET /resourcetypes/{resourceTypeId}` — Get Group Category
- `PUT /resourcetypes/{resourceTypeId}` [body] — Update resource
- `DELETE /resourcetypes/{resourceTypeId}`
- `GET /routines`
- `POST /routines` [body]
- `POST /routines/execute`
- `GET /routines/{routineId}`
- `PATCH /routines/{routineId}` ?dry_run [body]
- `DELETE /routines/{routineId}`
- `GET /routines/{routineId}/runs` ?include,with_potential_domain_objects
- `POST /routines/{routineId}/runs/bulk/{runAction}` [body]
- `POST /routines/{routineId}/runs/{runId}/{runAction}` [body]
- `POST /routines/{routineId}/steps/validate` [body]
- `POST /saml/acs` — TODO 200
- `GET /saml/login` — TODO 200
- `GET /saml/metadata` — TODO 200
- `GET /sso-logins` — Get all sso logins
- `DELETE /subscriptions/{personId}/{subject}/{subjectIdentifier}`
- `GET /translations/keysbytext` ?query — Get all translation keys, which match a translation
- `GET /website/data` ?include[]
- `POST /website/data` [body]
- `DELETE /website/data/{id}`
- `GET /website/starttest` — TODO
