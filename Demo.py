from pandas import read_csv, to_datetime
from matplotlib.pyplot import *
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import seaborn as sns
import tkinter as tk
from tkinter import ttk, filedialog, simpledialog, messagebox
import warnings
from sklearn.neighbors import KNeighborsClassifier, KNeighborsRegressor
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report, mean_squared_error
from sklearn.impute import SimpleImputer
import pandas as pd

warnings.filterwarnings('ignore')


class DataAnalyzerGUI:
    PLOTS = {"Histogram": "histogram", "Scatter": "scatter", "Heatmap": "heatmap", "Boxplot": "boxplot",
             "Distribution": "distribution"}
    MODELS = {"Train KNN": "train", "Predict": "predict"}

    def __init__(self, root):
        self.root = root
        self.root.title("Data Science Project")
        self.root.geometry("1400x900")
        self.df = self.raw_df = self.numeric_cols = self.cat_cols = None
        self.numeric_cols_raw = self.cat_cols_raw = self.target_col = self.model = None
        self.is_classification = True

        ttk.Style().theme_use('clam')
        self._setup_ui()

    def _setup_ui(self):
        main = ttk.Frame(self.root)
        main.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        left = ttk.LabelFrame(main, text="Options", padding=10)
        left.pack(side=tk.LEFT, fill=tk.BOTH, padx=5)

        ttk.Button(left, text="Load CSV", command=self.load_file, width=20).pack(pady=5, fill=tk.X)

        self.data_choice = tk.StringVar(value="Cleaned")
        ttk.Combobox(left, textvariable=self.data_choice, values=["Raw", "Cleaned"], state="readonly", width=18).pack(
            pady=5, fill=tk.X)

        ttk.Button(left, text="Data Info", command=self.show_data_info, width=20).pack(pady=5, fill=tk.X)
        ttk.Separator(left, orient='horizontal').pack(pady=10, fill=tk.X)

        self.buttons_frame = ttk.Frame(left)
        self.buttons_frame.pack(fill=tk.BOTH, expand=True)

        self.status = tk.StringVar(value="Ready")
        ttk.Label(self.root, textvariable=self.status, relief=tk.SUNKEN).pack(fill=tk.X, side=tk.BOTTOM, padx=5, pady=5)

        right = ttk.LabelFrame(main, text="Visualization", padding=5)
        right.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=5)
        self.canvas_frame = right
        self.current_canvas = None

    def load_file(self):
        file = filedialog.askopenfilename(filetypes=[("CSV", "*.csv")])
        if file:
            try:
                self.df = read_csv(file)
                self.raw_df = self.df.copy()
                self.preprocess_data()
                self._create_buttons()
                self.status.set(f"✓ Loaded {len(self.df)} rows")
            except Exception as e:
                self.status.set(f"✗ Error: {str(e)}")
                messagebox.showerror("Error", str(e))

    def preprocess_data(self):
        for df in [self.df, self.raw_df]:
            df.columns = df.columns.str.lower().str.strip()

        self.numeric_cols_raw = self.raw_df.select_dtypes(include="number").columns.tolist()
        self.cat_cols_raw = self.raw_df.select_dtypes(include="object").columns.tolist()

        self.df.drop_duplicates(inplace=True)
        self.numeric_cols = self.df.select_dtypes(include="number").columns.tolist()
        self.cat_cols = self.df.select_dtypes(include="object").columns.tolist()

        for col in self.numeric_cols:
            self.df[col].fillna(self.df[col].mean(), inplace=True)
        for col in self.cat_cols:
            mode = self.df[col].mode()
            self.df[col].fillna(mode[0] if not mode.empty else 'Unknown', inplace=True)

        for col in [c for c in self.df.columns if 'date' in c.lower()]:
            try:
                self.df[col] = to_datetime(self.df[col], errors="coerce")
            except:

                pass

        if self.numeric_cols:
            try:
                Q1 = self.df[self.numeric_cols].quantile(0.25)
                Q3 = self.df[self.numeric_cols].quantile(0.75)
                IQR = Q3 - Q1
                self.df = self.df[~((self.df[self.numeric_cols] < (Q1 - 1.5 * IQR)) | (
                            self.df[self.numeric_cols] > (Q3 + 1.5 * IQR))).any(axis=1)]
            except:
                pass

    def _create_buttons(self):
        for w in self.buttons_frame.winfo_children():
            w.destroy()
        for label, ptype in self.PLOTS.items():
            ttk.Button(self.buttons_frame, text=label, command=lambda p=ptype: self._plot(p), width=18).pack(pady=3,
                                                                                                             fill=tk.X)
        ttk.Separator(self.buttons_frame, orient='horizontal').pack(pady=8, fill=tk.X)
        for label, ftype in self.MODELS.items():
            ttk.Button(self.buttons_frame, text=label, command=lambda f=ftype: self._handle_model(f), width=18).pack(
                pady=3, fill=tk.X)

    def get_df(self):
        return self.raw_df if self.data_choice.get() == "Raw" else self.df

    def get_numeric(self):
        return self.numeric_cols_raw if self.data_choice.get() == "Raw" else self.numeric_cols

    def get_cat(self):
        return self.cat_cols_raw if self.data_choice.get() == "Raw" else self.cat_cols

    def show_data_info(self):
        df = self.get_df()
        if df is None:
            self.status.set("✗ No data")
            return

        info_window = tk.Toplevel(self.root)
        info_window.title("Data Information")
        info_window.geometry("1000x800")

        frame = ttk.Frame(info_window)
        frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        scrollbar = ttk.Scrollbar(frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        text = tk.Text(frame, font=("Courier", 9), yscrollcommand=scrollbar.set, wrap=tk.WORD)
        text.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=text.yview)

        info = f"""═══════════════════════════════════════════════════════════════════════════════════
                          DATA INFORMATION
═══════════════════════════════════════════════════════════════════════════════════

DATASET SHAPE: {df.shape[0]} rows × {df.shape[1]} columns

───────────────────────────────────────────────────────────────────────────────────
COLUMNS:
───────────────────────────────────────────────────────────────────────────────────
{', '.join(df.columns)}

───────────────────────────────────────────────────────────────────────────────────
DATA TYPES:
───────────────────────────────────────────────────────────────────────────────────
{df.dtypes.to_string()}

───────────────────────────────────────────────────────────────────────────────────
MISSING VALUES:
───────────────────────────────────────────────────────────────────────────────────
{df.isnull().sum().to_string()}

───────────────────────────────────────────────────────────────────────────────────
STATISTICAL SUMMARY:
───────────────────────────────────────────────────────────────────────────────────
{df.describe().round(3).to_string()}

───────────────────────────────────────────────────────────────────────────────────
FIRST 10 ROWS (Head):
───────────────────────────────────────────────────────────────────────────────────
{df.head(10).to_string()}

═══════════════════════════════════════════════════════════════════════════════════
"""

        text.insert(tk.END, info)
        text.config(state=tk.DISABLED)

        self.status.set(f"✓ Info window opened ({self.data_choice.get()})")

    def clear_canvas(self):
        if self.current_canvas:
            self.current_canvas.get_tk_widget().destroy()
            self.current_canvas = None

    def show_plot(self, fig):
        self.clear_canvas()
        self.current_canvas = FigureCanvasTkAgg(fig, master=self.canvas_frame)
        self.current_canvas.draw()
        self.current_canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

    def _plot(self, ptype):
        df = self.get_df()
        nums = self.get_numeric()
        cats = self.get_cat()

        if df is None:
            self.status.set("✗ No data")
            return

        try:
            if ptype == "histogram" and nums:
                fig = Figure(figsize=(10, 6), dpi=100)
                ax = fig.add_subplot(111)
                data = df[nums[0]].dropna()
                ax.hist(data, bins=30, color='steelblue', edgecolor='black', alpha=0.7)
                ax.set_title(f"Histogram - {nums[0]}", fontweight='bold', fontsize=12)
                ax.set_xlabel(nums[0])
                ax.set_ylabel("Frequency")
                ax.grid(alpha=0.3)

            elif ptype == "scatter" and len(nums) >= 2:
                fig = Figure(figsize=(10, 6), dpi=100)
                ax = fig.add_subplot(111)
                scatter = ax.scatter(df[nums[0]], df[nums[1]], c=df[nums[0]], cmap='viridis', alpha=0.6, s=30)
                ax.set_xlabel(nums[0], fontsize=10)
                ax.set_ylabel(nums[1], fontsize=10)
                ax.set_title(f"Scatter - {nums[0]} vs {nums[1]}", fontweight='bold', fontsize=12)
                fig.colorbar(scatter, ax=ax)
                ax.grid(alpha=0.3)

            elif ptype == "heatmap" and nums:
                fig = Figure(figsize=(10, 8), dpi=100)
                ax = fig.add_subplot(111)
                corr_data = df[nums].corr()
                sns.heatmap(corr_data, cmap='coolwarm', center=0, ax=ax, cbar_kws={"shrink": 0.8},
                            annot=False, fmt='.2f', square=True, linewidths=0.5)
                ax.set_title("Correlation Heatmap", fontweight='bold', fontsize=12)

            elif ptype == "boxplot" and nums:
                fig = Figure(figsize=(12, 6), dpi=100)
                ax = fig.add_subplot(111)
                cols_to_plot = nums[:10]
                ax.boxplot([df[c].dropna() for c in cols_to_plot], labels=cols_to_plot)
                ax.set_title("Boxplot - Features", fontweight='bold', fontsize=22)
                ax.set_xticklabels(cols_to_plot, rotation=45, ha='right', fontsize=8)
                ax.grid(alpha=0.3, axis='y')

            elif ptype == "distribution" and nums:
                fig = Figure(figsize=(14, 8), dpi=100)
                axes = fig.subplots(2, 3)
                for idx, col in enumerate(nums[:6]):
                    ax = axes[idx // 3, idx % 3]
                    data = df[col].dropna()
                    if len(data) > 0:
                        ax.hist(data, bins=30, color='steelblue', alpha=0.7, edgecolor='black')
                        ax.set_title(col, fontweight='bold', fontsize=9)
                        ax.set_ylabel("Frequency")
                        ax.grid(alpha=0.3)
                for idx in range(len(nums[:6]), 6):
                    axes[idx // 3, idx % 3].axis('off')
                fig.suptitle("Feature Distributions", fontweight='bold', fontsize=12)

            else:
                self.status.set("✗ Insufficient data")
                return

            fig.tight_layout()
            self.show_plot(fig)
            self.status.set(f"✓ Plot displayed")
        except Exception as e:
            self.status.set(f"✗ Error: {str(e)}")

    def _handle_model(self, ftype):
        if ftype == "train":
            self.train_knn()
        else:
            self.predict()

    def train_knn(self):
        df = self.get_df()
        if df is None:
            self.status.set("✗ No data")
            return

        target = simpledialog.askstring("Input", f"Enter target column:\n{', '.join(df.columns)}", parent=self.root)
        if target not in df.columns:
            self.status.set("✗ Invalid column")
            messagebox.showerror("Error", "Column not found!")
            return

        self.target_col = target
        y = df[target]
        X = df.drop(columns=[target])

        self.is_classification = y.dtype == 'O' or len(y.unique()) <= 20

        cat_pipe = Pipeline([
            ('impute', SimpleImputer(strategy='most_frequent')),
            ('encode', OneHotEncoder(handle_unknown='ignore', sparse_output=False))
        ])
        num_pipe = Pipeline([
            ('impute', SimpleImputer(strategy='mean')),
            ('scale', StandardScaler())
        ])

        preprocessor = ColumnTransformer([
            ('num', num_pipe, X.select_dtypes(include=['int64', 'float64']).columns),
            ('cat', cat_pipe, X.select_dtypes(include=['object']).columns)
        ], remainder='drop')

        model_cls = KNeighborsClassifier if self.is_classification else KNeighborsRegressor
        self.model = Pipeline([
            ('prep', preprocessor),
            ('model', model_cls(n_neighbors=5))
        ])

        try:
            X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
            self.model.fit(X_train, y_train)
            y_pred = self.model.predict(X_test)

            if self.is_classification:
                report = classification_report(y_test, y_pred)
                accuracy = f"Accuracy: {(y_pred == y_test).sum() / len(y_test) * 100:.2f}%"
                msg = f"{accuracy}\n\n{report}"
            else:
                rmse = mean_squared_error(y_test, y_pred, squared=False)
                msg = f"RMSE: {rmse:.4f}\nMAE: {(abs(y_pred - y_test)).mean():.4f}"

            messagebox.showinfo("Success", f"Model trained successfully!\n\n{msg}")
            self.status.set("✓ KNN model trained")
        except Exception as e:
            messagebox.showerror("Error", f"Training failed:\n{str(e)}")
            self.status.set(f"✗ Error: {str(e)}")

    def predict(self):
        if self.model is None:
            self.status.set("✗ Train model first")
            messagebox.showwarning("Warning", "Please train a model first!")
            return

        df = self.get_df()
        X = df.drop(columns=[self.target_col])
        inp = {}

        for col in X.columns:
            val = simpledialog.askstring("Input", f"Enter value for '{col}':", parent=self.root)
            if val is None:
                return
            inp[col] = [val]

        try:
            input_df = pd.DataFrame(inp)
            pred = self.model.predict(input_df)
            result = pred[0]
            messagebox.showinfo("Prediction Result", f"Predicted value: {result}")
            self.status.set(f"✓ Prediction made: {result}")
        except Exception as e:
            messagebox.showerror("Error", f"Prediction failed:\n{str(e)}")
            self.status.set(f"✗ Error: {str(e)}")


if __name__ == "__main__":
    root = tk.Tk()
    app = DataAnalyzerGUI(root)
    root.mainloop()