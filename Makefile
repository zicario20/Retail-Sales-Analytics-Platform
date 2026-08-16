install:
\tpip install -r requirements.txt

lint:
\truff check etl analysis tests

format:
\tblack etl tests

test:
\tpytest -q

pipeline:
\tpython etl/pipeline.py

generate-data:
\tpython etl/generate_sample_data.py --rows 1000

docker-up:
\tdocker compose up --build

docker-down:
\tdocker compose down -v

