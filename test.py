# for the next step lets see how to make a virtual environment in vscode for python 
# step 1 : 
# 1. Open your project in VS Code.
# 2. Open the integrated terminal in VS Code by going to View > Terminal
# 3. In the terminal, navigate to your project directory if you're not already there.
# 4. Create a virtual environment by running the following command:
#       python -m venv env
#       (You can replace "env" with your preferred name for the virtual environment.)
# 5. Activate the virtual environment:
#    - On Windows, run:
#      .\env\Scripts\activate
#           - I was getting an error saying ".\env\Scripts\activate : File C:\Users\HP\Desktop\python projects\venv\Scripts\Activate.ps1 cannot be loaded because running scripts is disabled on this system. For more information, see about_Execution_Policies at https:/go.microsoft.com/fwlink/?LinkID=135170."
#           - so to run that i had to make sure i did this : 
#                1. open powershell as admin 
#                2. run this command : Set-ExecutionPolicy RemoteSigned
#                3. type Y and hit enter
# 6. Once activated, you should see the name of your virtual environment in the terminal prompt.
# 7. You can now install packages using pip, and they will be installed in the virtual environment.
# 8. To deactivate the virtual environment, simply run:
#    deactivate
