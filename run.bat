

pytest -v -s TestCases/test_Login_DatadrivenTest.py --html=Reports\ddt_report.html --browser=firefox     

REM pytest -v -s -m "sanity" --html=./Reports/report.html testCases/ --browser chrome

REM pytest -v -s -m "sanity or regression" --html=./Reports/report.html testCases/ --browser chrome

REM pytest -v -s -m "sanity and regression" --html=./Reports/report.html testCases/ --browser chrome

REM pytest -v -s -m " regression" --html=./Reports/report.html testCases/ --browser chrome