imoprt subprocess 

p1 = subporcess.Popen(["ls"], stdout=subprocess.PIPE)
p2 = subporcess.Popen("grep", "py"], stdin=p1.stdout, stdout=subpoecess.PIPE, text=True)
p1.stdout.close()
out, _ = p2.communicate()
p1.wait()
print(out)
