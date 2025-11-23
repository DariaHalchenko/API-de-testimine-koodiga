import requests
import time

def base_json():
    return "https://jsonplaceholder.typicode.com"

# Fail tulemuste salvestamiseks
file = "results.txt"

def write_to_file(text):
    """Kirjutab teksti faili rea ülekandmisega"""
    with open(file, "a", encoding="utf-8") as f:
        f.write(text + "\n")

# 1. Tee GET päring ja prindi kogu JSON
def test_get_all_posts(base_url):
    r = requests.get(f"{base_url}/posts")
    write_to_file("1. JSON: ")
    write_to_file(str(r.json()))

# 2. Prindi ainult esimese elemendi andmed
def test_first_post(base_url):
    r = requests.get(f"{base_url}/posts")
    first = r.json()[0]
    write_to_file("\n2. Esimene postitus: ")
    write_to_file(str(first))

# 3. Loopi läbi kogu list ja prindi kõikide postide pealkirjad
def test_all_titles(base_url):
    r = requests.get(f"{base_url}/posts")
    posts = r.json()
    write_to_file("\n3. Kõikide postituste pealkirjad: ")
    for p in posts:
        write_to_file(p['title'])

# 4. Prindi kõigi postide arv (len)
def test_posts_count(base_url):
    r = requests.get(f"{base_url}/posts")
    posts = r.json()
    write_to_file(f"\n4. Postituste arv: {len(posts)}")

# 5. Prindi ainult need postid, mille userId = 1
def test_posts_user1(base_url):
    r = requests.get(f"{base_url}/posts")
    posts = r.json()
    # Loome kasutaja jaoks kuuluvate postituste nimekirja userId = 1
    user1_posts = [p for p in posts if p['userId'] == 1]
    write_to_file("\n5. Postitused userId = 1: ")
    write_to_file(str(user1_posts))

# 6. Loenda mitu postitust kuulub userId = 5 alla
def test_posts_user5_count(base_url):
    r = requests.get(f"{base_url}/posts")
    posts = r.json()
    # Loeme kasutaja userId = 5-ga kasutajale kuuluvate postituste arvu
    count = len([p for p in posts if p['userId'] == 5])
    write_to_file(f"\n6. Postituste arv userIdil = 5: {count}")

# 7. Otsi ja prindi kõik postid, mille pealkiri sisaldab sõna “qui”
def test_posts_title_qui(base_url):
    r = requests.get(f"{base_url}/posts")
    posts = r.json()
    # Loome nimekirja postitustest, mille pealkirjas on sõna "qui"
    qui_posts = [p for p in posts if "qui" in p['title']]
    write_to_file("\n7. Postitused 'qui'-ga pealkirjas: ")
    write_to_file(str(qui_posts))

# 8. Sorteeri kõik postid pealkirja pikkuse järgi ja prindi 5 lühimat
def test_5_shortest_titles(base_url):
    r = requests.get(f"{base_url}/posts")
    posts = r.json()
    # Sorteerime postituste nimekirja pealkirja pikkuse järgi (title) kõige lühemalt pikale
    sorted_posts = sorted(posts, key=lambda x: len(x['title']))
    write_to_file("\n8. 5 postitust kõige lühemate pealkirjadega: ")
    write_to_file(str(sorted_posts[:5]))

# 9. Küsi kasutajalt ID ning prindi selle posti sisu (või error)
def test_post_by_id(base_url):
    r = requests.get(f"{base_url}/posts")
    posts = r.json()
    post_id = int(input("\n9. Sisesta postituse ID: "))
    # Otsin postitust etteantud ID-ga (post_id) postituste nimekirjas 
    # Kui sellise ID-ga postitust ei ole, siis muutuv post on None
    write_to_file(f"\n9. Kasutaja sisestatud ID: {post_id}")
    post = next((p for p in posts if p['id'] == post_id), None)
    if post:
        write_to_file(f"Postitus: {post}")
    else:
        write_to_file("Sellise ID-ga postitust ei leidnud.")

# 10. Prindi ainult kõikide postide id väljad eraldi listina
def test_all_ids(base_url):
    r = requests.get(f"{base_url}/posts")
    posts = r.json()
    # Loome nimekirja kõigist postituste ID postitustest postituste nimekirjast
    ids = [p['id'] for p in posts]
    write_to_file("\n10. Kõik postituste ID: ")
    write_to_file(str(ids))

# 11. Tee GET päring Rick & Morty API-sse ja prindi “name” väärtused
def test_rick_names():
    r = requests.get("https://rickandmortyapi.com/api/character")
    chars = r.json()['results']
    write_to_file("\n11. Rick & Morty tegelaste nimed: ")
    for c in chars:
        write_to_file(c['name'])

# 12. Prindi Rick & Morty API-st kõik tegelased, kelle status = “Alive”
def test_rick_alive():
    r = requests.get("https://rickandmortyapi.com/api/character")
    chars = r.json()['results']
    # Loome nimekirja Rick & Morty tegelaste nimedest, kellel on "Alive" staatus
    alive = [c['name'] for c in chars if c['status'] == "Alive"]
    write_to_file("\n12. Alive staatusega tegelased: ")
    for name in alive:
        write_to_file(name)

# 13. GitHub API — prindi kasutaja “torvalds” repositoriyde nimed
def test_torvalds_repos():
    r = requests.get("https://api.github.com/users/torvalds/repos")
    repos = r.json()
    write_to_file("\n13. Torvalds repos: ")
    for repo in repos:
        write_to_file(repo['name'])

# 15. Mõõda API vastuse aeg ja prindi kas see on < 500ms
def test_response_time(base_url):
    start = time.time()
    requests.get(f"{base_url}/posts")
    # Eraldame päringu täitmise aja millisekundites
    elapsed = (time.time() - start) * 1000
    write_to_file(f"\n15. Vastamise aeg: {round(elapsed,2)} ms")
    write_to_file(f"Alla 500ms? {elapsed < 500}")

# Enne käivitamist puhastame faili
open("results.txt", "w").close()

# Kõigi funktsioonide väljakutse
base_url = base_json()
test_get_all_posts(base_url)
test_first_post(base_url)
test_all_titles(base_url)
test_posts_count(base_url)
test_posts_user1(base_url)
test_posts_user5_count(base_url)
test_posts_title_qui(base_url)
test_5_shortest_titles(base_url)
test_post_by_id(base_url)  
test_all_ids(base_url)
test_rick_names()
test_rick_alive()
test_torvalds_repos()
test_response_time(base_url)
