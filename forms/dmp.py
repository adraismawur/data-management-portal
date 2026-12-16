from wtforms import Form, FormField, RadioField, StringField, SubmitField, TextAreaField


class DataManagementCollectionSubform(Form):
    data_types = TextAreaField(
        label="What (types of) data will you collect or create?",
        description="This includes all raw, processed, and analysed data, models, code, applicationsa nd documentation and labjournals.",
    )
    collection_method = TextAreaField(
        label="How will the data be collected or created?"
    )
    estimated_size = StringField(
        label="What is the estimated size of the dataset?",
    )
    data_additions = TextAreaField(
        label="What documentation and procedures (code) will accompany the data?"
    )
    code_location = TextAreaField(
        label="Where will code be stored?",
    )
    code_publication = TextAreaField(
        label="How will code be published",
    )


class DataManagementStorageSubform(Form):
    data_storage = TextAreaField(
        label="How will the data be stored and backed up during the research?",
        description="For example: according to standard Data Management Plan procedures of the bioinformatics group, or according to the DMP requirements from WUR/NWO/EU, etc.",
    )
    access_management = TextAreaField(
        label="How will you manage access and security?",
        description="For example: through standard Linux user management.",
    )
    long_term_instructions = TextAreaField(
        label="Are there specific long-term storage instructions for the dataset?"
    )


class DataManagementSharingSubform(Form):
    method_data = TextAreaField(
        label="Will you share the data? If so, how?",
    )
    method_results = TextAreaField(
        label="Will you share the results? If so, how?",
    )
    restrictions = TextAreaField(
        label="Are any restrictions on data sharing required?",
    )


class DataManagementEthicalLegalSubform(Form):
    owner = TextAreaField(
        label="Who owns the data?",
    )
    permission = RadioField(
        label="Has the owner given permission to use the data?",
        choices=["Yes", "No"],
    )
    management = TextAreaField(
        label="How will you manage any ethical issues (if any?)",
    )
    copyright = TextAreaField(
        label="How will you manage copyright and Intellectual Property Rights (IPR) issues?",
    )


class DataManagementPlanForm(Form):
    collection = FormField(DataManagementCollectionSubform, label="Data collection")
    storage = FormField(DataManagementStorageSubform, label="Data storage")
    sharing = FormField(DataManagementSharingSubform, label="Data sharing")
    ethical_legal = FormField(
        DataManagementEthicalLegalSubform, label="Ethical and legal compliance"
    )
    submit = SubmitField("Create Data Management Plan")
