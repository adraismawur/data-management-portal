from datetime import datetime
from enum import Enum
from typing import List

from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import (
    Column,
    ForeignKey,
    Table,
    UniqueConstraint,
    create_engine,
)
from sqlalchemy.orm import (
    Mapped,
    relationship,
    scoped_session,
    sessionmaker,
    mapped_column,
)
from sqlalchemy.orm import DeclarativeBase

engine = create_engine("sqlite:///tmp/", echo=True)
db_session = scoped_session(
    sessionmaker(autocommit=False, autoflush=False, bind=engine)
)


class Base(DeclarativeBase):
    pass


class Document(Base):
    __tablename__ = "documents"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    form_type: Mapped[str] = mapped_column()
    content: Mapped[str] = mapped_column()
    signed_data_steward: Mapped[bool] = mapped_column(default=False)
    signed_author: Mapped[bool] = mapped_column(default=False)
    version: Mapped[int] = mapped_column(default=1)
    project_id: Mapped[int] = mapped_column(ForeignKey("projects.id"))

    def __init__(self, form_type, content, project_id):
        self.form_type = form_type
        self.content = content
        self.project_id = project_id


projects_users_association = Table(
    "projects_users",
    Base.metadata,
    Column("project_id", ForeignKey("projects.id")),
    Column("user_id", ForeignKey("users.id")),
)


class PROJECT_TYPE(Enum):
    PHD_CHAPTER = "PhD thesis chapter"
    MSC_THESIS = "MSc thesis"
    ARTICLE = "Journal Article"
    OTHER = "Other"


class PROJECT_STATE(Enum):
    PENDING = "Pending"
    WAITING_FOR_SIGNATURE = "Waiting for signature"
    MOVING_DATA = "Moving data"
    DONE = "Done"


class Project(Base):
    __tablename__ = "projects"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(unique=True)
    description: Mapped[str] = mapped_column()
    type_: Mapped[PROJECT_TYPE] = mapped_column(name="type")
    funding_agency: Mapped[str] = mapped_column()

    users: Mapped[List[User]] = relationship(secondary=projects_users_association)
    archives: Mapped[List[Archive]] = relationship(back_populates="project")

    dmp: Mapped[Document | None] = relationship(
        "Document",
        primaryjoin="and_(Project.id == Document.project_id, Document.form_type=='DMP')",
    )

    pcf: Mapped[Document | None] = relationship(
        "Document",
        primaryjoin="and_(Project.id == Document.project_id, Document.form_type=='PCF')",
    )

    def __init__(
        self, title: str, description: str, project_type: str, funding_agency: str
    ):
        self.title = title
        self.description = description
        self.type_ = project_type
        self.funding_agency = funding_agency

    @staticmethod
    def from_form(form) -> Project:
        required_fields = ["title", "description", "project_type", "funding_agency"]

        missing_fields = filter(
            lambda required_field: required_field not in form, required_fields
        )

        if any(missing_fields):
            raise KeyError(
                f"Required field not found on project form: {missing_fields}"
            )

        return Project(
            form.title.data,
            form.description.data,
            form.project_type.data,
            form.funding_agency.data,
        )


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column()
    email: Mapped[str] = mapped_column()
    role: Mapped[int] = mapped_column()

    is_authenticated: bool = False
    is_active = True
    is_anonymous = False

    def get_id(self):
        return str(self.id)

    def __init__(self, name, email, role):
        self.name = name
        self.email = email
        self.role = role


class TestLogin(Base):
    __tablename__ = "test_logins"

    id: Mapped[int] = mapped_column(ForeignKey("users.id"), primary_key=True)
    user_name: Mapped[str] = mapped_column()


class Archive(Base):
    __tablename__ = "archives"

    id: Mapped[int] = mapped_column(index=True, primary_key=True)
    project_id: Mapped[int] = mapped_column(ForeignKey("projects.id"))
    created_at: Mapped[datetime] = mapped_column()
    updated_at: Mapped[datetime] = mapped_column()
    completed_at: Mapped[datetime] = mapped_column(nullable=True)

    project: Mapped[Project] = relationship(back_populates="archives")

    locations: Mapped[List[ArchiveLocation]] = relationship(back_populates="archive")

    def __init__(self, project_id: int):
        self.project_id = project_id
        self.created_at = datetime.now()
        self.updated_at = datetime.now()

    def get_inferred_state(self):
        inferred_state_order = {
            ArchiveLocationState.FAILED: 0,
            ArchiveLocationState.INCOMPLETE: 1,
            ArchiveLocationState.SUBMITTED: 2,
            ArchiveLocationState.UNDER_REVIEW: 3,
            ArchiveLocationState.PENDING: 4,
            ArchiveLocationState.IN_PROGRESS: 5,
            ArchiveLocationState.FINISHED: 6,
        }

        inferred_state = ArchiveLocationState.FINISHED

        for location in self.locations:
            state_order = inferred_state_order[location.state]

            if state_order < inferred_state_order[inferred_state]:
                inferred_state = location.state

        return inferred_state

    def is_state(self, archive_location_state):
        return self.get_inferred_state() == archive_location_state

    def get_location_list(self):
        return ", ".join([location.type_.value for location in self.locations])


class ArchiveLocationType(Enum):
    SERVER_STORAGE = "WUR server storage"
    EXTERNAL_HDD = "External Hard Drive"
    GITLAB = "GitLab"
    GITHUB = "GitHub"
    DATA_DRYAD = "Data Dryad"
    NCBI = "NCBI"
    ENA = "ENA"
    DANS = "DANS"
    EVERNOTE = "Evernote"
    ZENODO = "Zenodo"
    OTHER = "Other"


class ArchiveLocationState(Enum):
    FAILED = "Failed"
    INCOMPLETE = "Incomplete"
    SUBMITTED = "Submitted"
    UNDER_REVIEW = "Under review"
    PENDING = "Pending"
    IN_PROGRESS = "In progress"
    FINISHED = "Finished"


class ArchiveLocation(Base):
    __tablename__ = "archive_locations"

    id: Mapped[int] = mapped_column(index=True, primary_key=True, autoincrement=True)
    archive_id: Mapped[int] = mapped_column(ForeignKey("archives.id"))
    type_: Mapped[ArchiveLocationType] = mapped_column(name="type")
    state: Mapped[ArchiveLocationState] = mapped_column()

    created_at: Mapped[datetime] = mapped_column()
    updated_at: Mapped[datetime] = mapped_column()
    completed_at: Mapped[datetime] = mapped_column(nullable=True)

    archive: Mapped[Archive] = relationship(back_populates="locations")

    paths: Mapped[List[ArchivePath]] = relationship()

    def __init__(self, archive_id: int, location_type: ArchiveLocationType):
        self.archive_id = archive_id
        self.type_ = location_type
        self.state = ArchiveLocationState.INCOMPLETE
        self.created_at = datetime.now()
        self.updated_at = datetime.now()


class ArchivePath(Base):
    __tablename__ = "archive_paths"

    id: Mapped[int] = mapped_column(index=True, primary_key=True, autoincrement=True)
    path: Mapped[str] = mapped_column()

    location_id: Mapped[int] = mapped_column(ForeignKey("archive_locations.id"))


db = SQLAlchemy(model_class=Base)
