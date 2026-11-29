"""Habilitación explícita por curso desde consola de aprovisionamiento confiable."""
import argparse
from contextlib import closing
from app import groups, teacher_courses


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--db", required=True)
    p.add_argument("--course-id", required=True)
    p.add_argument("--teacher-id", required=True)
    args = p.parse_args()
    with closing(groups.connect(args.db)) as db:
        teacher_courses.enable(db, args.course_id, args.teacher_id)
        print("Habilitación registrada:", args.course_id, args.teacher_id)


if __name__ == "__main__":
    main()
