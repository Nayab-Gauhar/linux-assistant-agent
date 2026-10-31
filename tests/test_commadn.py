from linux_assistant_agent.command_policy import check_command

print(check_command("lsusb"))
print(check_command("df -h"))
print(check_command("rm -rf /tmp/test"))
print(check_command("/usr/bin/rm file.txt"))
print(check_command(""))