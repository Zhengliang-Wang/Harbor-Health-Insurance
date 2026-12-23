# Enterprise model | Reading guide

Source: EDA Project Support Material, slide 5. This is a conceptual redesign. The proposed parent paths below summarize business associations. They do not reproduce every source connector or distinguish identifying line styles. The crow foot marks the dependent side (zero or more). A link instance references one participant per role. Gray boxes in detail views are references to other domains. Node subtitles show selected source fields, not necessarily keys. The executable subset has its own precise key constraints in prototype.



## Accounts

### Account-h

Parent roles: CompanyCode.

Selected source attributes: AccountName, AccountName2, LocationAddress1, LocationAddress2, LocationCity, LocationState, LocationZip, CompanyCode (FK), TaxIDNumber, NumberOfEmployees, NumberOfEmployessDate, ActivityStatus, ActivityStatusDate, GroupNumber, LegacyFlexID, AccountEstablishedDate, PlanYearStartDate, PlanYearEndDate, SubsequentYearStartDate, IndustryDescription, DualCompanyFlag, ComplexAccountFlag, StandardIndustryCode, AnnualizedPremuim, NoOuststandingInvoices, NoMonthsInactive, LastInvoicePaidDate, LastInvoicePaidDueDate, LastInvoiceGenDate, NextInvoiceGenDate, LastServiceCallDate, LastBillCount, DisabilityOfferingStartDate, LocationPhone, AddressInformationSource, WebAddress, SpecialHandlingCode, MultiLocationAccountFlag, PEOFlag, DisabilityOfferingTaxStatus, TransitOneFlag, HSAFlag, HRAFlag, DataConfidenceLevel, TotalPolicyCount, PendingAnnualizedPremium, PercentByLineOfBusiness, ScheduledLapseDate, PenetrationPercentage, NoFSAParticipants



### CompanyCode

Parent roles: Independent reference or master record.

Selected source attributes: CompanyCode, CompanyName, LegacyCompanyNo



### AccountLegacyAlias

Parent roles: Account-h.

Selected source attributes: AccountName (FK), AccountName2 (FK), LocationAddress1 (FK), LocationAddress2 (FK), LocationCity (FK), LocationState (FK), LocationZip (FK), AliasSource, AliasID, CompanyCode (FK), AliasName, AliasAddress1, AliasAddress2, AliasCity, AliasState, AliasZip, AliasPhone, AliasEMailAddress, AliasFax



### AccountRelation

Parent roles: Account-h, Account-h.

Selected source attributes: AccountName (FK), AccountName2 (FK), CompanyCode (FK), LocationAddress1 (FK), LocationAddress2 (FK), LocationCity (FK), LocationState (FK), LocationZip (FK), MasterAcctName (FK), MasterAcctName2 (FK), MasterAcctAddress1 (FK), MasterAcctAddress2 (FK), MasterAcctCity (FK), MasterAcctState (FK), MasterAcctZip (FK), RelationshipType, RelationTypeDate



### AcctAdmin

Parent roles: Independent reference or master record.

Selected source attributes: AdminLastName, AdminFirstName, AdminMiddleInitial, AdminSuffix, AdminAddress1, AdminAddress2, AdminCity, AdminState, AdminZip, Phone, FaxNumber, Gender, EMailAddress



### Acct_AcctAdmin

Parent roles: Account-h, AcctAdmin, AdminRole.

Selected source attributes: See participant roles above. No additional fields transcribed.



### Account_Member

Parent roles: Account-h, Customer.

Selected source attributes: AccountName (FK), AccountName2 (FK), LocationAddress1 (FK), LocationAddress2 (FK), LocationCity (FK), LocationState (FK), LocationZip (FK), CustLastName (FK), CustFirstName (FK), CustMiddleInitial (FK), CustDOB (FK), StartDate, CustSuffix (FK), CompanyCode (FK), FSAContributionAmount, CustBAcctDepartmentName, EndDate



### AccountEligibility

Parent roles: Account-h.

Selected source attributes: AccountName (FK), AccountName2 (FK), LocationAddress1 (FK), LocationAddress2 (FK), LocationCity (FK), LocationState (FK), LocationZip (FK), StartDate, CompanyCode (FK), Description, EndDate



### Account_Product

Parent roles: Account-h, Product-h.

Selected source attributes: LineOfBusiness (FK), AccountName (FK), AccountName2 (FK), LocationAddress1 (FK), LocationAddress2 (FK), LocationCity (FK), LocationState (FK), LocationZip (FK), StartDate, CompanyCode (FK), EndDate



### Account_BillingAccount

Parent roles: Account-h, BillingAccount-h.

Selected source attributes: AccountName (FK), AccountName2 (FK), LocationAddress1 (FK), LocationAddress2 (FK), LocationCity (FK), LocationState (FK), LocationZip (FK), CompanyCode (FK), BAcctName (FK), BAcctName2 (FK), BillingAddress1 (FK), BillingAddress2 (FK), BillingCity (FK), BillingState (FK), BillingZip (FK), RelationshipType, StartDate, BillingFrequency, NonBillableMonths, EnrollmentPeriodLength, FSAClaimsReimbursementMethod, FSAPlanType, FSA_URMCap, SpecificationCode, AccountType, RCodeAccountFlag, RCodeAssocFlag, RCodeCustomerFlag, PaymentCardFlag, DepartmentCode, FICAExemptionFlag, RailroadTaxExemptionFlag, ContributionPercentage, HighDeductibleMedicalPaymentPlanFlag, MedicalHealthInsuranceFlag, SinglePointBillingFlag, ExpressReconciliationFlag, FSAServiceFee, GracePeriodLength



### BillingAccount-h

Parent roles: Independent reference or master record.

Selected source attributes: BAcctName, BAcctName2, BillingAddress1, BillingAddress2, BillingCity, BillingState, BillingZip, GroupNumber, TaxIDNumber, GeoCode (FK), OnlineBillingFlag, ActivityStatus, ActivityStatusDate, WebAddress, PayrollProcessorFlag, BillingPhone, BillingAcctTypeDate, SpecialHandlingCode, ChangeFilesFlag, EnrollmentFileFlag, DebitCardFlag, BillingFileFlag, FTPSite, NextVisitDate, TerritoryName (FK), StateOperationName (FK), StateOperationDivisionName (FK), StateCode (FK), RegionName (FK), StartDate (FK)



### BAcctAdmin

Parent roles: Independent reference or master record.

Selected source attributes: AdminLastName, AdminFirstName, AdminMiddleInitial, AdminSuffix, AdminAddress1, AdminAddress2, AdminCity, AdminState, AdminZip, Phone, FaxNumber, Gender, EMailAddress



### BAcct_BAcctAdmin

Parent roles: BillingAccount-h, BAcctAdmin, AdminRole.

Selected source attributes: See participant roles above. No additional fields transcribed.



### BillingAccountEligibility

Parent roles: BillingAccount-h.

Selected source attributes: BAcctName (FK), BAcctName2 (FK), BillingAddress1 (FK), BillingAddress2 (FK), BillingCity (FK), BillingState (FK), BillingZip (FK), StartDate, EndDate, Description



### AdminRole

Parent roles: Independent reference or master record.

Selected source attributes: AdminRole, AdminDescription



### FLEXAgreement

Parent roles: Account-h.

Selected source attributes: ContractNumber (FK), LineOfBusiness (FK), SeriesName (FK), PlanName (FK), TransitOneFlag



## Distribution

### Associate-h

Parent roles: Independent reference or master record.

Selected source attributes: AssocLastName, AssocFirstName, AssocMiddleInitial, AssocSuffix, AssocDOB, TenureDate



### Account_Associate

Parent roles: Account-h, ManagerContract, AssociateRole.

Selected source attributes: SitCode (FK), CompanyCode (FK), WritingNumber (FK), AccountName (FK), AccountName2 (FK), LocationAddress1 (FK), LocationAddress2 (FK), LocationCity (FK), LocationState (FK), LocationZip (FK), Level (FK), IssueDate (FK), StartDate, Role (FK), StopDate



### Prospect

Parent roles: Associate-h.

Selected source attributes: ProspectName, ProspectAddress1, ProspectAddress2, ProspectCity, ProspectState, ProspectZip, AccountName (FK), AccountName2 (FK), LocationAddress1 (FK), LocationAddress2 (FK), LocationCity (FK), LocationState (FK), LocationZip (FK), CompanyCode (FK), ProspectPhone, ContactDate, AssocLastName (FK), AssocFirstName (FK), AssocMiddleInitial (FK), AssocSuffix (FK), AssocDOB (FK)



### PayAdvance

Parent roles: Associate-h.

Selected source attributes: PayAdvanceName, AssocLastName (FK), AssocFirstName (FK), AssocMiddleInitial (FK), AssocSuffix (FK), AssocDOB (FK), Amount



### Material

Parent roles: Independent reference or master record.

Selected source attributes: MaterialName, Description



### AssocMaterial

Parent roles: Associate-h, Material.

Selected source attributes: See participant roles above. No additional fields transcribed.



### ProspectItem

Parent roles: Prospect.

Selected source attributes: ProspectName (FK), ProspectAddress1 (FK), ProspectAddress2 (FK), ProspectCity (FK), ProspectState (FK), ProspectZip (FK), ItemName, Description



### WritingNumber

Parent roles: Associate-h, CompanyCode.

Selected source attributes: CompanyCode (FK), WritingNumber, IssueDate, Status, VestedFlag, TerminationDate, ReinstatementDate, NoPayRateNumerator, NoPayRateDenominator, DBAName (FK), AssocLastName (FK), AssocFirstName (FK), AssocMiddleInitial (FK), AssocSuffix (FK), AssocDOB (FK)



### License

Parent roles: Associate-h.

Selected source attributes: LicenseState, LicenseNumber, AgencyID (FK), LineOfBusiness (FK), IssueDate, ExpirationDate



### License_WritingNumber

Parent roles: License, WritingNumber.

Selected source attributes: See participant roles above. No additional fields transcribed.



### AssociateRole

Parent roles: Independent reference or master record.

Selected source attributes: Role, Description



### Premium_MgmtContract

Parent roles: ContractPremium, ManagerContract.

Selected source attributes: ContractNumber (FK), RiderName (FK), SitCode (FK), WritingNumber (FK), Level (FK), CompanyCode (FK), LineOfBusiness (FK), SeriesName (FK), PlanName (FK), PremiumCode (FK), IssueDate (FK), Amount, CommissionRate, PMR_C_Fields



### ManagerContract

Parent roles: WritingNumber, ManagerContract.

Selected source attributes: SitCode, CompanyCode (FK), WritingNumber (FK), Level (FK), IssueDate, ContractType, ContractSignDate, ContractProcessDate, ParentSitCode (FK), ParentCompanyCode (FK), ParentWritingNumber (FK), ParentLevel (FK), ParentIssueDate (FK), CommissionCode, Role (FK), TerritoryName (FK), StateOperationName (FK), StateOperationDivisionName (FK), StateCode (FK), RegionName (FK), DistrictName (FK), StartDate (FK), EndDate, AssocLastName (FK), AssocFirstName (FK), AssocMiddleInitial (FK), AssocSuffix (FK), AssocDOB (FK)



### Assoc_DBAs

Parent roles: Associate-h.

Selected source attributes: DBAName, AssocLastName (FK), AssocFirstName (FK), AssocMiddleInitial (FK), AssocSuffix (FK), AssocDOB (FK), DBA_TIN, AssocPhone, ConsolAssocID, CorpEMailAddress, AssocAddress1, AssocAddress2, AssocCity, AssocState, AssocZip, Description, StartDate, NationalInsuranceID



### AssocRelation

Parent roles: Associate-h, Associate-h.

Selected source attributes: RelationType, RelationTypeDate, AssocLastName (FK), AssocFirstName (FK), AssocMiddleInitial (FK), AssocSuffix (FK), AssocDOB (FK), RelLastName (FK), RelFirstName (FK), RelMiddleInitial (FK), RelSuffix (FK), RelDOB (FK), RelationTypeStopDate



### AssociateService

Parent roles: Account_Associate.

Selected source attributes: Role, SitCode (FK), CompanyCode (FK), WritingNumber (FK), AccountName (FK), AccountName2 (FK), LocationAddress1 (FK), LocationAddress2 (FK), LocationCity (FK), LocationState (FK), LocationZip (FK), Level (FK), IssueDate (FK), StartDate (FK), LastServiceDate, ServiceType



## Geography

### Contest

Parent roles: Independent reference or master record.

Selected source attributes: ContestName, StartDate, Prize, PrizeAmount, EndDate



### Assoc_Contest

Parent roles: Associate-h, Contest.

Selected source attributes: See participant roles above. No additional fields transcribed.



### Territory

Parent roles: Independent reference or master record.

Selected source attributes: TerritoryName, StartDate, EndDate



### StateOperationDivision

Parent roles: StateOperation.

Selected source attributes: StateOperationDivisionName, StateOperationName (FK), TerritoryName (FK), StateCode (FK), StartDate (FK), EndDate



### Region

Parent roles: StateOperationDivision.

Selected source attributes: RegionName, StateOperationDivisionName (FK), StateOperationName (FK), TerritoryName (FK), StateCode (FK), StartDate (FK), EndDate



### District

Parent roles: Region.

Selected source attributes: DistrictName, RegionName (FK), StateOperationDivisionName (FK), StateOperationName (FK), TerritoryName (FK), StateCode (FK), StartDate (FK), EndDate



### DistrictCoordinators

Parent roles: District, Employee.

Selected source attributes: DistrictName (FK), RegionName (FK), Role (FK), StateOperationDivisionName (FK), TerritoryName (FK), StateOperationName (FK), StateCode (FK), Level (FK), StartDate (FK), AssocLastName (FK), AssocFirstName (FK), AssocMiddleInitial (FK), AssocSuffix (FK), AssocDOB (FK), EndDate



### StateCoordinators

Parent roles: StateOperation, Employee.

Selected source attributes: StateOperationDivisionName (FK), Role (FK), TerritoryName (FK), StateOperationName (FK), StateCode (FK), Level (FK), StartDate (FK), AssocLastName (FK), AssocFirstName (FK), AssocMiddleInitial (FK), AssocSuffix (FK), AssocDOB (FK), EndDate



### RegionalCoordinators

Parent roles: Region, Employee.

Selected source attributes: RegionName (FK), StateOperationDivisionName (FK), Role (FK), TerritoryName (FK), StateOperationName (FK), StateCode (FK), Level (FK), StartDate (FK), AssocLastName (FK), AssocFirstName (FK), AssocMiddleInitial (FK), AssocSuffix (FK), AssocDOB (FK), EndDate



### ASC

Parent roles: Territory, Employee.

Selected source attributes: DistrictName (FK), RegionName (FK), StateOperationDivisionName (FK), TerritoryName (FK), StateOperationName (FK), StateCode (FK), Level (FK), StartDate (FK), AssocLastName (FK), AssocFirstName (FK), AssocMiddleInitial (FK), AssocSuffix (FK), AssocDOB (FK), EndDate



### ContestCriteria

Parent roles: Contest.

Selected source attributes: ContestName (FK), StartDate (FK), Criteria, Threshold



### Employee

Parent roles: Independent reference or master record.

Selected source attributes: EmployeeID, EmpLastName, EmpFirstName, EmpMiddleInital, EmpAddress1, EmpAddress2, EmpCity, EmpState, EmpZip



### Territory_Contest

Parent roles: Territory, Contest.

Selected source attributes: See participant roles above. No additional fields transcribed.



### StateOpDiv_Contest

Parent roles: StateOperationDivision, Contest.

Selected source attributes: See participant roles above. No additional fields transcribed.



### Regional_Contest

Parent roles: Region, Contest.

Selected source attributes: See participant roles above. No additional fields transcribed.



### District_Contest

Parent roles: District, Contest.

Selected source attributes: See participant roles above. No additional fields transcribed.



### StateOperation

Parent roles: Territory.

Selected source attributes: StateOperationName, TerritoryName (FK), StartDate (FK), EndDate



### CoordPosition_ProductionAsset

Parent roles: Employee, ManagerContract.

Selected source attributes: ContractNumber (FK), RiderName (FK), TerritoryName (FK), StateOperationName (FK), StateOperationDivisionName (FK), DistrictName (FK), RegionName (FK), LineOfBusiness (FK), SeriesName (FK), StateCode (FK), PlanName (FK), PremiumCode (FK), StartDate (FK), ProductionCreditSplitPercentage



## Products

### ProductPlanGuidelines

Parent roles: ProductRider-h.

Selected source attributes: PPGName, LineOfBusiness (FK), SeriesName (FK), RiderName (FK), PlanName (FK), Description



### ProductRider-h

Parent roles: ProductPlan-h.

Selected source attributes: LineOfBusiness (FK), SeriesName (FK), PlanName (FK), RiderName, RateBookLocationCode, Description, AnnualizedPremium



### ProductPlan-h

Parent roles: ProductSeries-h.

Selected source attributes: LineOfBusiness (FK), SeriesName (FK), PlanName, RatebookLocationCode, PlanCode, Description, Benefit, AnnualizedPremium



### ProductSeries-h

Parent roles: Product-h.

Selected source attributes: LineOfBusiness (FK), SeriesName, Description



### Product-h

Parent roles: Independent reference or master record.

Selected source attributes: LineOfBusiness, Description



### ProductSeriesGuideline

Parent roles: ProductSeries-h.

Selected source attributes: PSGName, LineOfBusiness (FK), SeriesName (FK), Description



### GovAgencyDefinition

Parent roles: Independent reference or master record.

Selected source attributes: AgencyID (FK), Definition



### GovernmentAgency

Parent roles: GovAgencyDefinition.

Selected source attributes: AgencyID, Name, Address1, Address2, City, State, ZipCode, Phone, ContactName, ContactEMailAddress



### ProductPlan_GovernmentAgency

Parent roles: ProductPlan-h, GovernmentAgency.

Selected source attributes: LineOfBusiness (FK), SeriesName (FK), AgencyID (FK), PlanName (FK)



### RenewalQualifierRate

Parent roles: ProductPlan-h.

Selected source attributes: SeriesName (FK), LineOfBusiness (FK)



### RateTier

Parent roles: RenewalQualifierRate.

Selected source attributes: SeriesName (FK), LineOfBusiness (FK)



## Policies

### Contract-h

Parent roles: ProductPlan-h, Account-h.

Selected source attributes: ContractNumber, LineOfBusiness (FK), SeriesName (FK), PlanName (FK), ActivityStatus, ActivityStatusDate, CoverageType, BillingMethod, AccountName (FK), AccountName2 (FK), LocationAddress1 (FK), LocationAddress2 (FK), LocationCity (FK), LocationState (FK), LocationZip (FK), CompanyCode (FK), IndividualCompanyCode (FK), SuspendCode, ExceptionCode, ModalPremium, AutoPremiumLoan, CreditCardNo, ExpirationDate, CardType, BankingTransitNumber, BankingAccountType, BankingAccountNumber, PremiumPaymentLimit, SubstandardRate, ValuationInterestCode, SupplementalBenefitPlan, SpecialAssemblyCode, InForceFlag, PayUpDate, Duration, Language, PMR_$_Fields, PMR_G3_Fields, PMR_QA_Fields, PMR_QB_Fields, PMR_QC_Fields, PMR_S_Fields



### ContractUnderwriting

Parent roles: Contract-h.

Selected source attributes: Underwriter, ContractNumber (FK), LineOfBusiness (FK), SeriesName (FK), PlanName (FK)



### Customer

Parent roles: Independent reference or master record.

Selected source attributes: CustLastName, CustFirstName, CustMiddleInitial, CustSuffix, CustDOB, CustSalutation, CusteMailAddress, Gender, SSN_TIN, SSNType, CustomerLegacyID, WithholdingCode, PreferredLanguage, StartDate, EndDate, PMR_N_Fields, PMR_Y_Fields



### CustomerRelation

Parent roles: Customer, Customer.

Selected source attributes: CustLastName (FK), CustFirstName (FK), CustMiddleInitial (FK), CustSuffix (FK), CustDOB (FK), RelationLastName (FK), RelationFirstName (FK), RelationMiddleInitial (FK), RelationSuffix (FK), RelationDOB (FK), RelationToCustomer, StartDate, EndDate



### LifeBenefit

Parent roles: LifePolicy, ContractBenefit.

Selected source attributes: ContractNumber (FK), SeriesName (FK), LineOfBusiness (FK), PlanName (FK), RiderName (FK), PMR_A_Life_Fields, PMR_R_Fields, PMR_V_Fields



### CustomerAddress

Parent roles: Customer.

Selected source attributes: CustLastName (FK), CustFirstName (FK), CustMiddleInitial (FK), CustSuffix (FK), CustDOB (FK), CustAddress1, CustAddress2, CustCity, CustState, CustZip, AnnualStartDate, AnnualEndDate, PMR_Z_Fields



### CustomerImage

Parent roles: Customer.

Selected source attributes: DocumentID, CustLastName (FK), CustFirstName (FK), CustMiddleInitial (FK), CustSuffix (FK), CustDOB (FK), ImageType, ImageFileLocation, DateReceived



### UnderWritingImage

Parent roles: ContractUnderwriting.

Selected source attributes: Underwriter (FK), ContractNumber (FK), DocumentID, LineOfBusiness (FK), SeriesName (FK), PlanName (FK), ImageFileLocation, Karz, DateReceived



### LifePolicy

Parent roles: Contract-h.

Selected source attributes: ContractNumber (FK), LineOfBusiness (FK), SeriesName (FK), PlanName (FK), InvestmentCode, DeclaredSourceCode, InterestType, Principal, InterestRate, AccruedInterest, BillingCode, PaidToDate, LastActivityDate, LegalLastName, LegalFirstName, LegalMiddleInitial, LegalNameChangeReason, CashValue, Mortality, PMR_D_Fields



### AHBenefit

Parent roles: AHPolicy, ContractBenefit.

Selected source attributes: ContractNumber (FK), LineOfBusiness (FK), SeriesName (FK), PlanName (FK), RiderName (FK), PMR_A_AH_Fields, PMR_X_Fields



### AHPolicy

Parent roles: Contract-h.

Selected source attributes: ContractNumber (FK), LineOfBusiness (FK), SeriesName (FK), PlanName (FK)



### ContractingPartyInRole

Parent roles: Customer, Contract-h, ContractingPartyRole.

Selected source attributes: See participant roles above. No additional fields transcribed.



### ContractingPartyRole

Parent roles: Independent reference or master record.

Selected source attributes: Role, Description



### BenefitForBenefitingParty

Parent roles: Customer, ContractBenefit.

Selected source attributes: See participant roles above. No additional fields transcribed.



### AHPolicyEvent

Parent roles: AHPolicy.

Selected source attributes: ContractNumber (FK), LineOfBusiness (FK), SeriesName (FK), PlanName (FK), PMR_M0_Fields, PMR_M1_Fields, PMR_M2_Fields, PMR_M3_Fields, PMR_M4_Fields



### LifePolicyEvent

Parent roles: LifePolicy.

Selected source attributes: ContractNumber (FK), LineOfBusiness (FK), SeriesName (FK), PlanName (FK), PMR_M1_Fields, PMR_M4_Fields, PMR_M5_Fields, PMR_M6_Fields, PMR_M7_Fields



### Contract_PayAdvance

Parent roles: Contract-h, PayAdvance.

Selected source attributes: ContractNumber (FK), LineOfBusiness (FK), SeriesName (FK), PlanName (FK), PMR_G1_Fields, PMR_G2_Fields



### AHPremium

Parent roles: AHBenefit, ContractPremium.

Selected source attributes: ContractNumber (FK), LineOfBusiness (FK), SeriesName (FK), PlanName (FK), RiderName (FK), PremiumCode (FK), PMR_P_AH_Fields



### LifePremium

Parent roles: LifeBenefit, ContractPremium.

Selected source attributes: ContractNumber (FK), LineOfBusiness (FK), SeriesName (FK), PlanName (FK), RiderName (FK), PremiumCode (FK), PMR_A_Life_Fields, PMR_B_Life_Fields, PMR_P_Life_Fields, PMR_W_Fields



### LifeFinancial

Parent roles: LifePolicy.

Selected source attributes: ContractNumber (FK), SeriesName (FK), LineOfBusiness (FK), PlanName (FK), RiderName (FK), PMR_E_Life_Fields, PMR_F_Life_Fields



### ContractBenefit

Parent roles: Contract-h, ProductRider-h.

Selected source attributes: ContractNumber (FK), LineOfBusiness (FK), SeriesName (FK), PlanName (FK), RiderName (FK), PolicyCountContribution



### ContractPremium

Parent roles: ContractBenefit.

Selected source attributes: PremiumCode, ContractNumber (FK), LineOfBusiness (FK), SeriesName (FK), PlanName (FK), RiderName (FK), AnnualizedPremium, ProcessDate, AppSignDate



### CustomerAlias

Parent roles: Customer.

Selected source attributes: CustLastName (FK), CustFirstName (FK), CustMiddleInitial (FK), CustSuffix (FK), CustDOB (FK), AliasLastName, AliasFirstName, AliasMiddleInitial, AliasSuffix, AliasDOB, AliasSalutation, AliaseMailAddress, Gender, SSN_TIN, SSNType



## Settlement

### ClaimantImage

Parent roles: Claimant/Participant.

Selected source attributes: DocumentID, ContractNumber (FK), ClaimNumber (FK), LineOfBusiness (FK), SeriesName (FK), PlanName (FK), ImageFileLocation, DateReceived, DatePending



### Invoice

Parent roles: BillingAccount-h.

Selected source attributes: InvoiceNumber, BAcctName (FK), BAcctName2 (FK), BillingAddress1 (FK), BillingAddress2 (FK), BillingCity (FK), BillingState (FK), BillingZip (FK), CustLastName (FK), CustFirstName (FK), CustMiddleInitial (FK), CustSuffix (FK), CustDOB (FK), PaidDate, DueDate, RunDate



### BillingAccount_Remittance

Parent roles: BillingAccount-h, Remittance.

Selected source attributes: See participant roles above. No additional fields transcribed.



### Remittance

Parent roles: FinancialInstitution.

Selected source attributes: ContractNumber (FK), FIName (FK), FIAddress1 (FK), FIPhone (FK), FINAddress2 (FK), FINCity (FK), FINState (FK), FINZip (FK), LineOfBusiness (FK), SeriesName (FK), PlanName (FK), CustFirstName (FK), CustMiddleInitial (FK), CustLastName (FK), CustDOB (FK), RemittanceFreq, RemittanceDate, PaymentMethod, PaymentDate, CustSuffix (FK)



### Claimant/Participant

Parent roles: Claim, Customer, Contract-h.

Selected source attributes: ContractNumber (FK), ClaimNumber (FK), LineOfBusiness (FK), SeriesName (FK), PlanName (FK), CustLastName (FK), CustFirstName (FK), CustDOB (FK), ParticipantLastName (FK), ParticipantFirstName (FK), ParticipantDOB (FK), ParticipantMiddleInitial (FK), CustMiddleInitial (FK), ParticipantSuffix (FK), CustSuffix (FK)



### FinancialInstitution

Parent roles: Independent reference or master record.

Selected source attributes: FIName, FIAddress1, FINAddress2, FINCity, FINState, FINZip, FIPhone



### ClaimEvent

Parent roles: Claim.

Selected source attributes: See participant roles above. No additional fields transcribed.



### ClaimImage

Parent roles: Claim.

Selected source attributes: DocumentID, ClaimNumber (FK), DocumentClass, ImageType, DateReceived, ProcessedDate



### Claim

Parent roles: Contract-h.

Selected source attributes: ClaimNumber, ClaimDate, SettlementDate, WellnessEligibilityDate



### ClaimNote

Parent roles: Claim.

Selected source attributes: ClaimNumber (FK), ContractNumber (FK), LineOfBusiness (FK), SeriesName (FK), PlanName (FK)



### Coverage_Claim

Parent roles: Claim, ContractBenefit.

Selected source attributes: See participant roles above. No additional fields transcribed.



### InvoiceDetail

Parent roles: Invoice, ContractPremium.

Selected source attributes: InvoiceNumber (FK), BAcctName (FK), BillingAddress1 (FK), BillingAddress2 (FK), BillingCity (FK), BillingState (FK), BillingZip (FK), BAcctName2 (FK), InvoiceLineNumber, ContractNumber (FK), DetailID, ConversionPendingFlag, PaidAheadFlag, PremiumSubTotal, LineOfBusiness (FK), SeriesName (FK), PlanName (FK)



### InvoiceGrouping

Parent roles: BillingAccount-h.

Selected source attributes: See participant roles above. No additional fields transcribed.



### InvoiceDetailActivity

Parent roles: InvoiceDetail.

Selected source attributes: InvoiceNumber (FK), BAcctName (FK), BillingAddress1 (FK), BillingAddress2 (FK), BillingCity (FK), BillingState (FK), BillingZip (FK), BAcctName2 (FK)

