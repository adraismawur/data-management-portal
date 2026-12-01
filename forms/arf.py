from wtforms import (
    Form,
    FormField,
    RadioField,
    SelectField,
    SelectMultipleField,
    StringField,
    TextAreaField,
)


class ArchivalRequestForm(Form):
    storage_locations = SelectMultipleField(
        label="Data storage location(s)",
        description="Select all applicable options",
        choices=[
            "WUR server storage",
            "External Hard Drive",
            "GitLab",
            "GitHub",
            "Data Dryad",
            "NCBI",
            "ENA",
            "DANS",
            "Evernote",
            "Zenodo",
            "Other",
        ],
    )

    data_types = SelectMultipleField(
        description="Select all types and/or formats of data associated with the project.",
        choices=[
            "Raw sequence data",
            "Processed sequence data",
            "Raw metabolomics data",
            "Processed metabolomics data",
            "Database",
            "Code/Scripts",
            "Documentation",
            "Lab Journal",
            "Model",
            "Annotated sequence data",
            "Annotated matabolomics data",
            "Other",
        ],
    )
