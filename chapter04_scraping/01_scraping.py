'''
- 웹 크롤링   : 검색 엔진의 구축 등을 위하여 특정한 방법으로 웹 페이지를 수집하는 프로그램
- 웹 스크래핑 : 웹에서 데이터를 수집하는 프로그램

- robots.txt
: 웹 크롤러가 웹사이트에 접근하기 전, 어떤 페이지를 수집해도 되는지에 대한 규칙을 확인하는 일종의 가이드라인 역할

- 크롤링 라이브러리 beautifulsoup4 설치
pip install beautifulsoup4

- beautifulsoup4 Docs
https://www.crummy.com/software/BeautifulSoup/bs4/doc/
'''
from bs4 import BeautifulSoup


html_doc = """
<html>
    <head><title>The Dormouse's story</title></head>
<body>
    <p class="title"><b>The Dormouse's story</b></p>

    <p class="story">
        Once upon a time there were three little sisters; and their names were
            <a href="http://example.com/elsie" class="sister" id="link1">Elsie</a>,
            <a href="http://example.com/lacie" class="sister" id="link2">Lacie</a> and
            <a href="http://example.com/tillie" class="sister" id="link3">Tillie</a>;
        and they lived at the bottom of a well.
    </p>

    <p class="story">...</p>
"""

soup = BeautifulSoup(html_doc, "html.parser")

# 태그 정렬
print(soup.prettify())

# title 태그 값 출력
print(soup.title)

# 가장 처음에 존재하는 p태그 값 출력
print(soup.p)

# p태그 중 클래스가 story인 값 출력
print(soup.find("p", "story"))