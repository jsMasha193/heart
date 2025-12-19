# Heart Pattern Generator

Генератор сердечка из точек с использованием Snakemake.

## Возможности
- Создает ASCII арт в форме сердца из точек
- Использует Snakemake для управления workflow
- Прост в запуске и воспроизведении

## Быстрый старт

```bash
# Клонируйте репозиторий
git clone https://github.com/jsMasha193/heart.git
cd heart

# Создайте окружение Conda
conda env create -f environment.yml
conda activate snake-heart

# Запустите пайплайн
snakemake --cores 1

# Посмотрите результат
cat heart_output.txt