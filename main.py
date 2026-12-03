def entry_line() -> str:
    return "One sunrise without it and you're not immortal anymore — you're dust with great cheekbones."


def main() -> None:
    line = entry_line()
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
