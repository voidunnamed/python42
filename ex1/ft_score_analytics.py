import sys

def ft_score_analytics():
    argvLen = len(sys.argv)
    if (argvLen >= 2):
        score = []
        for i in range(1, argvLen):
            try:
                score.append(float(sys.argv[i]))
            except ValueError:
                print(f"Invalid score: {sys.argv[i]}. Please provide numeric values.")
                return
    if (argvLen >= 2) and len(score) == 0:
        print("No score provided. Usage: python3 ft_score_analytics.py <score1> <score2> ...")

if __name__ == "__main__":
    print("=== Score Analytics ===")
    ft_score_analytics()