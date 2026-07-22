from datetime import datetime

from sqlalchemy import (
    create_engine,
    Column,
    Integer,
    Float,
    String,
    Boolean,
)

from sqlalchemy.orm import (
    declarative_base,
    sessionmaker,
)


# ==================================================
# DATABASE CONFIGURATION
# ==================================================

DATABASE_URL = "sqlite:///./sentinelos.db"


engine = create_engine(
    DATABASE_URL,
    connect_args={
        "check_same_thread": False
    },
)


SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)


Base = declarative_base()


# ==================================================
# SENSOR RECORD MODEL
# ==================================================

class SensorRecord(Base):

    __tablename__ = "sensor_records"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    simulation_time = Column(
        String,
        nullable=False,
    )

    gas = Column(
        Float,
        nullable=False,
    )

    temperature = Column(
        Float,
        nullable=False,
    )

    pressure = Column(
        Float,
        nullable=False,
    )

    workers = Column(
        Integer,
        nullable=False,
    )

    hot_work = Column(
        Boolean,
        nullable=False,
    )

    maintenance = Column(
        Boolean,
        nullable=False,
    )

    event = Column(
        String,
        nullable=False,
    )

    risk_probability = Column(
        Float,
        nullable=False,
    )

    risk_level = Column(
        String,
        nullable=False,
    )

    created_at = Column(
        String,
        default=lambda: datetime.now().isoformat(),
    )


# ==================================================
# CREATE DATABASE TABLES
# ==================================================

Base.metadata.create_all(
    bind=engine
)


# ==================================================
# SAVE SENSOR RECORD
# ==================================================

def save_sensor_record(data, risk):

    db = SessionLocal()

    try:

        record = SensorRecord(

            simulation_time=data["time"],

            gas=data["gas"],

            temperature=data["temperature"],

            pressure=data["pressure"],

            workers=data["workers"],

            hot_work=data["hot_work"],

            maintenance=data["maintenance"],

            event=data["event"],

            risk_probability=risk["probability"],

            risk_level=risk["level"],

        )

        db.add(record)

        db.commit()

        db.refresh(record)

        return record

    finally:

        db.close()


# ==================================================
# GET SENSOR HISTORY
# ==================================================

def get_history(limit=50):

    db = SessionLocal()

    try:

        records = (
            db.query(SensorRecord)
            .order_by(
                SensorRecord.id.desc()
            )
            .limit(limit)
            .all()
        )

        return records

    finally:

        db.close()


# ==================================================
# GET ANALYTICS
# ==================================================

def get_analytics():

    db = SessionLocal()

    try:

        records = (
            db.query(SensorRecord)
            .all()
        )

        total_readings = len(records)


        # ------------------------------------------
        # EMPTY DATABASE
        # ------------------------------------------

        if total_readings == 0:

            return {

                "total_readings": 0,

                "critical_incidents": 0,

                "medium_incidents": 0,

                "low_incidents": 0,

                "average_risk": 0,

                "maximum_risk": 0,

            }


        # ------------------------------------------
        # INCIDENT COUNTS
        # ------------------------------------------

        critical_incidents = sum(

            1

            for record in records

            if record.risk_level == "CRITICAL"

        )


        medium_incidents = sum(

            1

            for record in records

            if record.risk_level == "MEDIUM"

        )


        low_incidents = sum(

            1

            for record in records

            if record.risk_level == "LOW"

        )


        # ------------------------------------------
        # AVERAGE RISK
        # ------------------------------------------

        total_risk = sum(

            record.risk_probability

            for record in records

        )


        average_risk = (

            total_risk
            / total_readings

        )


        # ------------------------------------------
        # MAXIMUM RISK
        # ------------------------------------------

        maximum_risk = max(

            record.risk_probability

            for record in records

        )


        # ------------------------------------------
        # RETURN ANALYTICS
        # ------------------------------------------

        return {

            "total_readings":
                total_readings,

            "critical_incidents":
                critical_incidents,

            "medium_incidents":
                medium_incidents,

            "low_incidents":
                low_incidents,

            "average_risk":
                round(
                    average_risk,
                    2
                ),

            "maximum_risk":
                maximum_risk,

        }


    finally:

        db.close()