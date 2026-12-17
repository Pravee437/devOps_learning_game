"""DevOps Quest - learn DevOps by playing. Run: python devops_quest.py"""
import random

# Command levels: (task, accepted answers, what it teaches)
COMMAND_LEVELS = {
    "Linux": [
        ("List all files, including hidden ones, with details.", ["ls -la", "ls -al", "ls -l -a", "ls -a -l"], "-l shows details, -a shows hidden files."),
        ("Show disk space usage in a human readable form.", ["df -h"], "df checks disks, du checks folders."),
        ("Follow the file app.log live.", ["tail -f app.log"], "-f keeps printing new lines as they arrive."),
        ("Make deploy.sh executable.", ["chmod +x deploy.sh"], "+x adds execute permission."),
        ("Find lines containing ERROR in app.log.", ["grep error app.log", "grep 'error' app.log", 'grep "error" app.log'], "grep searches text. Add -i to ignore case."),
    ],
    "Git": [
        ("Create and switch to a new branch called fix.", ["git checkout -b fix", "git switch -c fix"], "Work on branches, keep main clean."),
        ("Stage all changes.", ["git add .", "git add -a", "git add --all"], "Staging picks what goes into the next commit."),
        ("Commit with the message init", ['git commit -m "init"', "git commit -m 'init'", "git commit -m init"], "A commit is a saved snapshot."),
        ("Download remote changes and merge them into your branch.", ["git pull"], "pull = fetch + merge."),
        ("Undo the last commit safely by creating a new commit.", ["git revert head"], "revert is safe on shared branches, reset rewrites history."),
    ],
    "Docker": [
        ("Build an image tagged web from the current folder.", ["docker build -t web ."], "-t names the image, . is the build context."),
        ("Run image web in the background, host port 8080 to container port 80.", ["docker run -d -p 8080:80 web"], "-p is host:container."),
        ("List running containers.", ["docker ps", "docker container ls"], "Add -a to see stopped ones too."),
        ("See the logs of a container named api.", ["docker logs api"], "First place to look when a container dies."),
        ("Start all services in docker-compose.yml in the background.", ["docker compose up -d", "docker-compose up -d"], "Compose runs multi-container apps."),
    ],
    "Kubernetes": [
        ("List all pods in the current namespace.", ["kubectl get pods", "kubectl get pod", "kubectl get po"], "A pod is the smallest deployable unit."),
        ("Show detailed events for a pod named api.", ["kubectl describe pod api"], "Events explain why a pod is stuck."),
        ("Scale deployment web to 3 replicas.", ["kubectl scale deployment web --replicas=3", "kubectl scale deploy web --replicas=3", "kubectl scale deployment/web --replicas=3"], "Replicas give availability."),
        ("Apply the config in app.yaml.", ["kubectl apply -f app.yaml"], "Declarative: describe what you want."),
        ("Roll back deployment web to the previous version.", ["kubectl rollout undo deployment web", "kubectl rollout undo deployment/web", "kubectl rollout undo deploy web", "kubectl rollout undo deploy/web"], "Rollbacks are your safety net."),
    ],
}

# Pipeline levels: stages in the CORRECT order
PIPELINES = [
    ("Basic CI/CD", ["Checkout code", "Install dependencies", "Run tests", "Build app", "Deploy"]),
    ("Docker delivery", ["Checkout code", "Run tests", "Build image", "Scan image", "Push to registry", "Deploy container"]),
    ("Safe release", ["Deploy to staging", "Smoke test staging", "Manual approval", "Deploy to production", "Monitor metrics"]),
]

# Incidents: (alert, [(step question, options, correct option, why)])
INCIDENTS = [
    ("ALERT: Website returns 502 Bad Gateway.", [
        ("What do you check first?", ["Reboot the server", "Check if the app container is running", "Delete the logs"], 2, "502 means the proxy cannot reach the app."),
        ("The container exited. Next?", ["Read docker logs", "Rebuild everything", "Buy a bigger server"], 1, "Logs tell you why it died."),
        ("Logs say: missing DATABASE_URL. Fix?", ["Hardcode password in code", "Add the env variable and redeploy", "Ignore it"], 2, "Config and secrets live outside code."),
    ]),
    ("ALERT: Disk is 98% full on the build server.", [
        ("First step?", ["Find what uses space with df and du", "rm -rf /", "Restart Jenkins"], 1, "Measure before deleting anything."),
        ("Old Docker images take 60 GB. Next?", ["Format the disk", "docker image prune -a", "Stop all builds forever"], 2, "Prune removes images no container uses."),
        ("Stop it happening again?", ["Check manually every day", "Hope", "Scheduled cleanup plus a disk alert"], 3, "Automate anything that repeats."),
    ]),
]


class Player:
    def __init__(self):
        self.score = 0
        self.lives = 3

    def right(self, points, note):
        self.score += points
        print(f"  Correct! +{points}  ({note})")

    def wrong(self, note):
        self.lives -= 1
        print(f"  Wrong. Lives left: {self.lives}")
        print(f"  {note}")


def ask(prompt):
    return " ".join(input(prompt).strip().split())


def command_level(player, name):
    print(f"\n=== {name} level === (type the command, 'skip' to see the answer)")
    for task, answers, note in random.sample(COMMAND_LEVELS[name], len(COMMAND_LEVELS[name])):
        print(f"\nTask: {task}")
        for attempt in (1, 2):
            reply = ask("  $ ").lower()
            if reply in [a.lower() for a in answers]:
                player.right(10 if attempt == 1 else 5, note)
                break
            if reply == "skip" or attempt == 2:
                player.wrong(f"Answer: {answers[0]}  ({note})")
                break
            print(f"  Try again. Hint: starts with '{answers[0].split()[0]}'")
        if player.lives <= 0:
            return


def pipeline_level(player):
    print("\n=== Pipeline Builder === (put the stages in order, e.g. 2 1 3)")
    for title, correct in PIPELINES:
        shuffled = correct[:]
        while shuffled == correct:
            random.shuffle(shuffled)
        print(f"\n{title}:")
        for i, stage in enumerate(shuffled, 1):
            print(f"  {i}. {stage}")
        while True:
            parts = ask("Order: ").replace(",", " ").split()
            if sorted(parts) == sorted(str(i) for i in range(1, len(correct) + 1)):
                break
            print(f"  Enter each number from 1 to {len(correct)} once, with spaces.")
        flow = " -> ".join(correct)
        if [shuffled[int(p) - 1] for p in parts] == correct:
            player.right(25, flow)
        else:
            player.wrong(f"Correct flow: {flow}")
        if player.lives <= 0:
            return


def incident_level(player):
    print("\n=== Incident Response === (pick a number)")
    for alert, steps in INCIDENTS:
        print(f"\n{alert}")
        for question, options, answer, why in steps:
            print(f"\n{question}")
            for i, option in enumerate(options, 1):
                print(f"  {i}. {option}")
            valid = [str(i) for i in range(1, len(options) + 1)]
            choice = ask("> ")
            while choice not in valid:
                choice = ask(f"  Type {', '.join(valid)}: ")
            if int(choice) == answer:
                player.right(15, why)
            else:
                player.wrong(f"Better: {options[answer - 1]}  ({why})")
            if player.lives <= 0:
                return
        print("\n  Incident handled.")


def rank(score):
    for limit, title in [(340, "DevOps Architect"), (250, "Senior Engineer"), (100, "DevOps Engineer")]:
        if score >= limit:
            return title
    return "Intern"


def main():
    levels = [(name, lambda p, n=name: command_level(p, n)) for name in COMMAND_LEVELS]
    levels += [("Pipeline Builder", pipeline_level), ("Incident Response", incident_level)]
    player, done = Player(), set()
    print("\n*** DEVOPS QUEST ***")
    while player.lives > 0 and len(done) < len(levels):
        print(f"\nScore: {player.score}   Lives: {player.lives}")
        for i, (name, _) in enumerate(levels, 1):
            print(f"  {i}. {name}{'  [done]' if i in done else ''}")
        print("  0. Quit")
        choice = ask("Choose a level: ")
        if choice == "0":
            break
        if not (choice.isdecimal() and 1 <= int(choice) <= len(levels)):
            print("  Pick a number from the list.")
            continue
        number = int(choice)
        if number in done:
            print("  Already done, pick another.")
            continue
        levels[number - 1][1](player)
        if player.lives > 0:
            done.add(number)
            player.lives = 3  # fresh lives for each level
    if player.lives <= 0:
        print("\nGAME OVER. Production is down. Run it again!")
    elif len(done) == len(levels):
        print("\nYou cleared every level!")
    print(f"Final score: {player.score}   Rank: {rank(player.score)}\n")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nBye!")