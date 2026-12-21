import argparse
from .server import serve,db
def main():
 p=argparse.ArgumentParser(); p.add_argument("command",choices=["serve","status"]); a=p.parse_args()
 if a.command=="serve":serve()
 else:print({"tasks":len(db.tasks()),"events":len(db.events()),"learnings":len(db.learnings())})
if __name__=="__main__":main()
