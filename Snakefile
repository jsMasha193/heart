rule all:
    input:
        "heart_output.txt"

rule create_heart:
    output:
        "heart_output.txt"
    shell:
        """
        python scripts/draw_heart.py
        """