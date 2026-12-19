import sys

def ft_command_quest():
    argvLen = len(sys.argv)
    print("program name:", sys.argv[0].replace("\\", "/").split("/")[-1])
    if argvLen < 2:
        print("No argument")
    elif argvLen >= 2:
        print("Argument received:", argvLen - 1)
        for i in range(1, argvLen):
            print(f"Argument {i}: {sys.argv[i]}")
    print("Total arguments:", argvLen)


if __name__ == "__main__":
    print("=== Command Quest ===")
    ft_command_quest()