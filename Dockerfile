# Reproducible grading environment: same Python and libraries on every machine.
FROM python:3.12-slim
WORKDIR /grader
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY grade.py .
COPY grader/ grader/
COPY submissions/ submissions/
ENTRYPOINT ["python", "grade.py"]
CMD ["submissions/reference_solution.py"]
