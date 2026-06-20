from sqlalchemy import desc, func
from sqlalchemy.orm import Session

from backend.models import QueryLog


class AnalyticsService:
    def __init__(
        self,
        db: Session,
    ):
        self.db = db

    def get_total_questions(self) -> int:
        return self.db.query(QueryLog).count()

    def get_average_latency(self) -> float:

        average = (
            self.db.query(
                func.avg(QueryLog.response_time)
            ).scalar()
        )

        return round(float(average or 0), 2)

    def get_successful_answers(self) -> int:

        return (
            self.db.query(QueryLog)
            .filter(
                QueryLog.is_answer_found.is_(True)
            )
            .count()
        )

    def get_failed_answers(self) -> int:

        return (
            self.db.query(QueryLog)
            .filter(
                QueryLog.is_answer_found.is_(False)
            )
            .count()
        )

    def get_success_rate(self) -> float:

        total = self.get_total_questions()

        if total == 0:
            return 0.0

        success = self.get_successful_answers()

        return round(
            (success / total) * 100,
            2,
        )

    def get_top_questions(self):

        rows = (
            self.db.query(
                QueryLog.question,
                func.count(QueryLog.id).label("count"),
            )
            .group_by(QueryLog.question)
            .order_by(desc("count"))
            .limit(5)
            .all()
        )

        return [
            {
                "question": row.question,
                "count": row.count,
            }
            for row in rows
        ]

    def get_recent_queries(self):

        rows = (
            self.db.query(QueryLog)
            .order_by(
                QueryLog.created_at.desc()
            )
            .limit(10)
            .all()
        )

        return [
            {
                "question": row.question,
                "answered": row.is_answer_found,
                "response_time": row.response_time,
                "timestamp": row.created_at.strftime(
                    "%Y-%m-%d %H:%M:%S"
                ),
            }
            for row in rows
        ]

    def get_analytics(self):

        return {
            "total_questions": self.get_total_questions(),
            "average_response_time": self.get_average_latency(),
            "successful_answers": self.get_successful_answers(),
            "failed_answers": self.get_failed_answers(),
            "success_rate": self.get_success_rate(),
            "top_questions": self.get_top_questions(),
            "recent_queries": self.get_recent_queries(),
        }