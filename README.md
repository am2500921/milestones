# Student Grade Management System

## system files:
full code: https://github.com/am2500921/milestones/blob/debac817d13e02a3e4776cab37fc8f7a56a9d447/all_milestones.py     
test file: https://github.com/am2500921/milestones/blob/debac817d13e02a3e4776cab37fc8f7a56a9d447/TestStudentSystem.py

## System Description
This is a system program that stores information about students. It is built with normal Python functions and classes, with no extra libraries needed. Each student has a name, an ID and a list of grades, undergraduates have a major, graduates have program_title, and the program works out their average and letter grade. It creates a readable text file (students.txt) that shows the stored information. The program is designed not to crash when normal problems happen, such as a missing file, a badly written line in the file, or a grade outside the 0 to 100 range, it just shows an error message.

## Usage

This system is used for:

Organizing: sort students by their average grade     
Storing: save all student records to a text file and read them back later            
Editing: add grades to a student or change a record, then save the file again

## Code Breakdown

All code is in `student_grade_system.py`.
All this runs from the same file (instructions on how to use it further down). The test also is in the same file at the end runs on its own.
| Part | What it does | Example |
|---|---|---|
| `Student` | Base class with `name`, `student_id` and private `__grades` | `salma = Student("Salma", "12345")` |
| `add_grades(grade)` | Adds a grade; raises `ValueError` if it is not between 0 and 100, gives the message "Grade must be between 0 and 100." | `salma.add_grades(85)`<br>`salma.add_grades(92)`<br>`salma.add_grades(78)`|
| `get_grades()` | Returns a copy of the grades, so they can only be changed through `add_grades` | `salma.get_grades()` gives `[85, 92, 78]` |
| `calculate_average()` | Returns the average, or 0 if there are no grades | `salma.calculate_average()` gives `85.0` |
| `calculate_grade()` | Returns A (90+), B (80+), C (70+), D (60+), F, or "No grades" | `salma.calculate_grade()` gives `B` |
| `UndergraduateStudent` | Takes everything from `Student` and adds `major`, overrides `display_info()` | `salma = UndergraduateStudent("Salma", "12345", "Computer Engineering")`<br>(use this instead of the `Student` line to give Salma a major) |
| `GraduateStudent` | Takes everything from `Student` and adds `program_title`, overrides `display_info()` | `omar = GraduateStudent("Omar", "67890", "MSc Robotics")`<br>`omar.add_grades(70)`<br>`omar.add_grades(65)`<br>`omar.add_grades(80)` |
| `display_info()` | Prints the student's details: name, student ID, grades, average, final grade, and the major or program title | `salma.display_info()` prints:<br>`Student Name: Salma`<br>`Student ID: 12345`<br>`Grades: [85, 92, 78]`<br>`Average: 85.0`<br>`Final Grade: B`<br>`Major: Computer Engineering` |
| `grades_sort(students)` | Returns the students sorted by average, lowest first | `grades_sort([salma, omar])` gives Omar first (average 71.67), then Salma (average 85.0) |
| `save_students(students, filename)` | Writes one student per line to a text file | `save_students([salma, omar])` creates `students.txt` |
| `read_students(filename)` | Reads students from a file; handles a missing file and skips invalid lines (you must do a save_students step before trying this step) | `students = read_students()` gives the list of Salma and Omar<br>(or `read_students("myfile.txt")`) |
| `TestStudentSystem` | Unit tests | Nothing to type: the tests run automatically when you run `python student_grade_system.py` |

### Preview 

Each line in `students.txt` looks like this:

```
Type|Name|ID|Major or Program Title|Grades separated by commas
Undergraduate|Salma|12345|Computer Engineering|85,92,78
```

## Testing

The tests are at the bottom of `all_milestones.py` and run automatically with the program. They check that:

| Test | What it checks |Outcome if it fails|
|---|---|---|
| `test_correct_average` | A student with valid grades gets the correct average |Shows `FAIL: test_correct_average` and a message like `AssertionError: 91.0 != 90`. When average is calculated wrongly|
| `test_invalid_grades_rejected` | Grades below 0 or above 100 are rejected |Shows `FAIL: test_invalid_grades_rejected` and `AssertionError: ValueError not raised`. alarms the code allows invaild inputs but doesn't crash.|
| `test_no_grades` | A student with no grades is handled correctly |Shows `ERROR: test_no_grades` and a message like `ZeroDivisionError: division by zero`. The program doesn't crashes when a student has no grades but fails the test.|
| `test_file_read_correctly` | A saved file is read back correctly |Shows `FAIL: test_file_read_correctly` and a message like `AssertionError: '2' != 'Mona'`. The information read from the file does not match what was saved.|
| `test_missing_file` | A missing file does not crash the program |Shows `ERROR: test_missing_file` and a message like `FileNotFoundError: No such file or directory`. The program would have crashed when the file is missing.|

a separate file is made for just the test cases:

```bash
python TestStudentSystem.py
```


## Deployment (Raspberry Pi)

Deployment means putting the program on the Raspberry Pi and checking that it works there. Everything is done in the **Linux terminal**, the window where you type a command and press Enter. 

You need a Raspberry Pi running Raspberry Pi OS, connected to the internet (Wi-Fi or Ethernet), with a keyboard and screen or an SSH connection from another computer.

### Step 1: Transfer the code to the Raspberry Pi

**Option A: download it from GitHub **

Open the terminal on the Pi and type:

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPO.git
cd YOUR_REPO
```

- `git clone` downloads your project from GitHub onto the Pi.
- `cd YOUR_REPO` moves the terminal into the downloaded folder.
- If it says `git: command not found`, install Git with `sudo apt install git -y` and try again.

**Option B: copy it from your computer with SCP**

1. On the Pi, find its IP address and create a folder for the project:
   ```bash
   hostname -I
   mkdir YOUR_REPO
   ```
2. On your own computer, in the folder that holds the files, copy them across (replace `192.168.1.105` with the Pi's IP address):
   ```bash
   scp student_grade_system.py requirements.txt student@192.168.1.105:~/YOUR_REPO/
   ```
3. If the connection is refused, turn SSH on at the Pi with `sudo raspi-config`, then choose **Interface Options → SSH → Enable**.

### Step 2: Find your way around the terminal

These few commands are all you need. Example of using them:

```
student@raspberrypi:~/YOUR_REPO $ pwd
/home/student/YOUR_REPO
student@raspberrypi:~/YOUR_REPO $ ls
README.md  requirements.txt  student_grade_system.py
```

| Command | What it does | Example |
|---|---|---|
| `pwd` | Shows which folder you are in | `pwd` |
| `ls` | Lists the files in the folder | `ls` |
| `cd` | Moves into a folder | `cd YOUR_REPO` |
| `cat` | Shows what is inside a file | `cat students.txt` |
| `nano` | Opens a file so you can edit it | `nano students.txt` |

### Step 3: Set up the environment

A **virtual environment** is a private space for the project, so it runs the same way on every device. Create and turn it on with:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

- Your prompt now starts with `(venv)`, which means the environment is on.
- To turn the environment off, type `deactivate`.
- If it says `No module named venv`, install it with `sudo apt install python3-venv -y` and try again.

### Step 4: Run the program (execution)

```bash
python student_grade_system.py
```

`python` is the command that runs a Python file, and `student_grade_system.py` is the file to run. The program displays the students, sorts them, saves `students.txt`, and then runs the tests. The start of the output looks like this:

```
Student Name: Salma
Student ID: 12345
Grades: [85, 92, 78]
Average: 85.0
Final Grade: B
Major: Computer Engineering
```

The program worked if the output ends with `OK`:

```
Ran 5 tests in 0.001s

OK
```

### Step 5: Interact with the results

After the program has run, use the terminal to look at what it created:

```
(venv) student@raspberrypi:~/YOUR_REPO $ ls
README.md  requirements.txt  student_grade_system.py  students.txt  venv
(venv) student@raspberrypi:~/YOUR_REPO $ cat students.txt
Undergraduate|Salma|12345|Computer Engineering|85,92,78
Graduate|Omar|67890|MSc Robotics|70,65,80
```

| Task | Command |
|---|---|
| Read the saved records | `cat students.txt` |
| Edit the records by hand | `nano students.txt` (save with `Ctrl+O` then `Enter`, close with `Ctrl+X`) |
| Keep a backup copy | `cp students.txt backup.txt` |
| Get the newest version of the code | `git pull` |
| Copy the records to your own computer | `scp student@192.168.1.105:~/YOUR_REPO/students.txt .` (run this on your computer) |

Running the program again saves the example students over `students.txt`. Make a backup with `cp students.txt backup.txt` before you run it if you have edited the file.

### If something goes wrong

| Problem | Fix |
|---|---|
| `python: command not found` | Turn the environment on with `source venv/bin/activate`, or type `python3` instead of `python` |
| `No such file or directory` | You are in the wrong folder. Type `pwd` and `ls` to check, then `cd` into the project folder |
| `git clone` fails | Check the internet with `ping -c 4 google.com`, and check the repository link |


## Author comment 
Try to have fun using this, its not very non-coder friendly and need you to understand quite a bit before using it, but its a work in progress and hopefully a better user interface is developed.  But hey it works! Also one of the milestones required us to add a student and their grades that's why when the code runs there is already someone saved, feel free to remove Salma if you can.

## Declaration of AI Use

I declare that Generative AI was used to support. AI was used to make the structure of the tables and layout, pointing out any user errors that might be encountered and how to make it easier to navigate the code in the Readme.md file and fixed the mistakes made in my initial code. The use of AI-generated content did not exceed 40% of the submitted work. I have independently reviewed and verified all technical content, sources, references, calculations, engineering decisions, and submitted work.

`Azza Mohamed AM2500921`
