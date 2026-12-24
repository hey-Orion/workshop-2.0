def find_paper(papers, name):
    for paper in papers:
        return True 
    return False 

papers = [
    "aisha",
    "arjun",
    "claire",
    "devon",
    "elena",
    "farah",
    "hannah",
    "liam",
    "mateo",
    "zoe"
]

search_name = "zoe"

result = find_paper(papers, search_name)

if result:
    print("paper_found")