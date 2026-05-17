import pandas as pd
import matplotlib.pyplot as plt


def parse_csv(file_path="small_dataset.csv"):
    try:
        # Primeiro tenta o separador usado no Excel PT.
        df = pd.read_csv(file_path, sep=";", encoding="utf-8-sig")

        # Fallback caso o ficheiro tenha sido criado com vírgula.
        if len(df.columns) == 1:
            df = pd.read_csv(file_path, sep=",", encoding="utf-8-sig")

        print("CSV loaded successfully.")
        print("\nData:")
        print(df)
        print("\nColumn types:")
        print(df.dtypes)

        numeric_df = df.select_dtypes(include="number")
        if not numeric_df.empty:
            stats = pd.DataFrame(
                {
                    "mean": numeric_df.mean(),
                    "median": numeric_df.median(),
                    "std": numeric_df.std(),
                }
            )
            print("\nSimple statistics (numeric columns):")
            print(stats)
        else:
            print("\nNo numeric columns found for statistics.")

        x_col = None
        y_col = None

        if {"col1", "col2"}.issubset(df.columns):
            x_col, y_col = "col1", "col2"
        elif {"number_1", "number_2"}.issubset(df.columns):
            x_col, y_col = "number_1", "number_2"

        if x_col and y_col:
            plt.scatter(df[x_col], df[y_col])
            plt.title(f"Scatter plot of {x_col} vs {y_col}")
            plt.xlabel(x_col)
            plt.ylabel(y_col)
            plt.grid(True, alpha=0.3)
            plt.show()
        else:
            print("\nScatter plot skipped: expected columns 'col1'/'col2' or 'number_1'/'number_2'.")

        return df
    except FileNotFoundError:
        print(f"File not found: {file_path}")
    except Exception as error:
        print(f"Error reading CSV: {error}")


if __name__ == "__main__":
    parse_csv()
