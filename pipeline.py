import os
import argparse
import pandas as pd
import matplotlib.pyplot as plt


RAW_DATA_PATH = "data/raw/sales_raw.csv"
PROCESSED_DATA_PATH = "data/processed/sales_processed.csv"
REPORT_PATH = "reports/summary_report.txt"
FIGURES_DIR = "reports/figures"


def ingest_data(file_path):
	"""
	Load raw CSV data into a Pandas DataFrame.
	"""
	print("Step 1: Ingesting raw dataset...")

	df = pd.read_csv(file_path)

	print("Raw dataset loaded successfully.")
	print(f"Rows loaded: {df.shape[0]}")
	print(f"Columns loaded: {df.shape[1]}")

	return df


def inspect_data(df):
	"""
	Print basic information about the dataset.
	"""
	print("\n--- Dataset Preview ---")
	print(df.head())

	print("\n--- Dataset Info ---")
	print(f"Rows: {df.shape[0]}")
	print(f"Columns: {df.shape[1]}")

	print("\n--- Missing Values ---")
	print(df.isnull().sum())

	print("\n--- Duplicate Rows ---")
	print(df.duplicated().sum())

	print("\n--- Data Types ---")
	print(df.dtypes)


def clean_and_preprocess_data(df):
	"""
	Clean and preprocess the raw sales dataset.
	"""
	print("\nStep 2: Cleaning and preprocessing data...")

	cleaned_df = df.copy()

	# Standardize column names
	cleaned_df.columns = (
		cleaned_df.columns
		.str.strip()
		.str.lower()
		.str.replace(" ", "_")
	)

	# Remove duplicate rows
	before_duplicates = cleaned_df.shape[0]
	cleaned_df = cleaned_df.drop_duplicates()
	after_duplicates = cleaned_df.shape[0]
	duplicates_removed = before_duplicates - after_duplicates

	# Clean text columns
	text_columns = ["customer_name", "product_category", "region", "payment_method"]

	for column in text_columns:
		cleaned_df[column] = cleaned_df[column].astype(str).str.strip()

	# Convert numeric columns
	cleaned_df["quantity"] = pd.to_numeric(cleaned_df["quantity"], errors="coerce")
	cleaned_df["unit_price"] = pd.to_numeric(cleaned_df["unit_price"], errors="coerce")

	# Fill missing quantity with 1
	cleaned_df["quantity"] = cleaned_df["quantity"].fillna(1)

	# Fill missing unit price with median unit price
	median_price = cleaned_df["unit_price"].median()
	cleaned_df["unit_price"] = cleaned_df["unit_price"].fillna(median_price)

	# Convert order date to datetime
	cleaned_df["order_date"] = pd.to_datetime(cleaned_df["order_date"], errors="coerce")

	# Remove rows with invalid dates
	before_invalid_dates = cleaned_df.shape[0]
	cleaned_df = cleaned_df.dropna(subset=["order_date"])
	after_invalid_dates = cleaned_df.shape[0]
	invalid_dates_removed = before_invalid_dates - after_invalid_dates

	print(f"Duplicates removed: {duplicates_removed}")
	print(f"Rows with invalid dates removed: {invalid_dates_removed}")
	print("Cleaning and preprocessing completed.")

	return cleaned_df


def transform_data(df):
	"""
	Add calculated columns and prepare data for analysis.
	"""
	print("\nStep 3: Transforming data...")

	transformed_df = df.copy()

	transformed_df["total_sales"] = (
		transformed_df["quantity"] * transformed_df["unit_price"]
	)

	transformed_df["order_month"] = (
		transformed_df["order_date"].dt.to_period("M").astype(str)
	)

	transformed_df["order_day"] = transformed_df["order_date"].dt.day_name()

	print("Transformation completed.")
	print("New columns added: total_sales, order_month, order_day")

	return transformed_df


def analyze_data(df):
	"""
	Generate basic business insights from the processed data.
	"""
	print("\nStep 4: Analyzing data...")

	total_revenue = df["total_sales"].sum()
	average_order_value = df["total_sales"].mean()
	total_orders = df["order_id"].nunique()

	sales_by_region = (
		df.groupby("region")["total_sales"]
		.sum()
		.sort_values(ascending=False)
	)

	sales_by_category = (
		df.groupby("product_category")["total_sales"]
		.sum()
		.sort_values(ascending=False)
	)

	sales_by_month = (
		df.groupby("order_month")["total_sales"]
		.sum()
		.sort_index()
	)

	insights = {
		"total_revenue": total_revenue,
		"average_order_value": average_order_value,
		"total_orders": total_orders,
		"sales_by_region": sales_by_region,
		"sales_by_category": sales_by_category,
		"sales_by_month": sales_by_month,
		"top_region": sales_by_region.idxmax(),
		"top_category": sales_by_category.idxmax(),
	}

	print("Analysis completed.")

	return insights


def display_insights(insights):
	"""
	Print analysis results in the command line.
	"""
	print("\n--- Pipeline Insights ---")
	print(f"Total Orders: {insights['total_orders']}")
	print(f"Total Revenue: ${insights['total_revenue']:,.2f}")
	print(f"Average Order Value: ${insights['average_order_value']:,.2f}")

	print("\n--- Sales by Region ---")
	print(insights["sales_by_region"]) 

	print("\n--- Sales by Product Category ---")
	print(insights["sales_by_category"]) 

	print("\n--- Sales by Month ---")
	print(insights["sales_by_month"]) 

	print("\n--- Key Findings ---")
	print(f"Top Region: {insights['top_region']}")
	print(f"Top Category: {insights['top_category']}")


def plot_sales_by_region(insights):
	"""
	Generate and save a bar chart for sales by region.
	"""
	plt.figure(figsize=(8, 5))
	insights["sales_by_region"].plot(kind="bar")
	plt.title("Total Sales by Region")
	plt.xlabel("Region")
	plt.ylabel("Total Sales")
	plt.tight_layout()

	output_path = os.path.join(FIGURES_DIR, "sales_by_region.png")
	plt.savefig(output_path)
	plt.close()

	print(f"Saved chart: {output_path}")


def plot_sales_by_category(insights):
	"""
	Generate and save a bar chart for sales by product category.
	"""
	plt.figure(figsize=(8, 5))
	insights["sales_by_category"].plot(kind="bar")
	plt.title("Total Sales by Product Category")
	plt.xlabel("Product Category")
	plt.ylabel("Total Sales")
	plt.tight_layout()

	output_path = os.path.join(FIGURES_DIR, "sales_by_category.png")
	plt.savefig(output_path)
	plt.close()

	print(f"Saved chart: {output_path}")


def plot_sales_by_month(insights):
	"""
	Generate and save a line chart for monthly sales.
	"""
	plt.figure(figsize=(8, 5))
	insights["sales_by_month"].plot(kind="line", marker="o")
	plt.title("Monthly Sales Trend")
	plt.xlabel("Month")
	plt.ylabel("Total Sales")
	plt.tight_layout()

	output_path = os.path.join(FIGURES_DIR, "sales_by_month.png")
	plt.savefig(output_path)
	plt.close()

	print(f"Saved chart: {output_path}")


def generate_visualizations(insights):
	"""
	Generate all pipeline visualizations.
	"""
	print("\nStep 5: Generating visualizations...")

	os.makedirs(FIGURES_DIR, exist_ok=True)

	plot_sales_by_region(insights)
	plot_sales_by_category(insights)
	plot_sales_by_month(insights)

	print("Visualizations generated successfully.")


def save_processed_dataset(df, output_path):
	"""
	Save the cleaned and transformed dataset.
	"""
	print("\nStep 6: Saving processed dataset...")

	os.makedirs(os.path.dirname(output_path), exist_ok=True)

	df.to_csv(output_path, index=False)

	print(f"Processed dataset saved to: {output_path}")


def save_summary_report(insights, output_path):
	"""
	Save analysis insights to a text report.
	"""
	print("\nStep 7: Saving summary report...")

	os.makedirs(os.path.dirname(output_path), exist_ok=True)

	with open(output_path, "w") as file:
		file.write("Sales Data Pipeline Summary Report\n")
		file.write("==================================\n\n")

		file.write(f"Total Orders: {insights['total_orders']}\n")
		file.write(f"Total Revenue: ${insights['total_revenue']:,.2f}\n")
		file.write(f"Average Order Value: ${insights['average_order_value']:,.2f}\n\n")

		file.write("Sales by Region:\n")
		file.write(insights["sales_by_region"].to_string())
		file.write("\n\n")

		file.write("Sales by Product Category:\n")
		file.write(insights["sales_by_category"].to_string())
		file.write("\n\n")

		file.write("Sales by Month:\n")
		file.write(insights["sales_by_month"].to_string())
		file.write("\n\n")

		file.write("Key Findings:\n")
		file.write(f"Top Region: {insights['top_region']}\n")
		file.write(f"Top Category: {insights['top_category']}\n")

	print(f"Summary report saved to: {output_path}")


def run_pipeline():
	"""
	Run the full end-to-end data pipeline.
	"""
	print("Starting End-to-End Data Pipeline")
	print("=================================")

	raw_df = ingest_data(RAW_DATA_PATH)

	inspect_data(raw_df)

	cleaned_df = clean_and_preprocess_data(raw_df)

	processed_df = transform_data(cleaned_df)

	insights = analyze_data(processed_df)

	display_insights(insights)

	generate_visualizations(insights)

	save_processed_dataset(processed_df, PROCESSED_DATA_PATH)

	save_summary_report(insights, REPORT_PATH)

	print("\nPipeline completed successfully!")


def run_pipeline_with_args(input_path, processed_output_path, report_output_path):
	"""
	Run the pipeline using command-line file paths.
	"""
	print("Starting Automated End-to-End Data Pipeline")
	print("==========================================")

	raw_df = ingest_data(input_path)

	inspect_data(raw_df)

	cleaned_df = clean_and_preprocess_data(raw_df)

	processed_df = transform_data(cleaned_df)

	insights = analyze_data(processed_df)

	display_insights(insights)

	generate_visualizations(insights)

	save_processed_dataset(processed_df, processed_output_path)

	save_summary_report(insights, report_output_path)

	print("\nAutomated pipeline completed successfully!")


if __name__ == "__main__":
	parser = argparse.ArgumentParser(
		description="Run an end-to-end sales data pipeline."
	)

	parser.add_argument(
		"--input",
		default=RAW_DATA_PATH,
		help="Path to the raw input CSV file."
	)

	parser.add_argument(
		"--processed-output",
		default=PROCESSED_DATA_PATH,
		help="Path to save the processed CSV file."
	)

	parser.add_argument(
		"--report-output",
		default=REPORT_PATH,
		help="Path to save the summary report."
	)

	args = parser.parse_args()

	run_pipeline_with_args(
		input_path=args.input,
		processed_output_path=args.processed_output,
		report_output_path=args.report_output,
	)