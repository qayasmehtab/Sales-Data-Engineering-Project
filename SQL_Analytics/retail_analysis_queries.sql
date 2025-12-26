SELECT * FROM df_orders;

SELECT TOP 10 product_id, SUM(profit) AS total_profit
FROM df_orders
GROUP BY product_id
ORDER BY total_profit DESC;
SELECT region, SUM(sale_price) AS total_sales
FROM df_orders
GROUP BY region
ORDER BY total_sales DESC;
WITH YearlySales AS (
    SELECT 
        YEAR(order_date) AS order_year,
        SUM(sale_price) AS total_sales
    FROM df_orders
    GROUP BY YEAR(order_date)
)
SELECT 
    current_year.order_year AS Current_Year,
    current_year.total_sales AS Current_Year_Sales,
    previous_year.order_year AS Previous_Year,
    previous_year.total_sales AS Previous_Year_Sales,
    (current_year.total_sales - previous_year.total_sales) AS Sales_Difference,
    CAST(((current_year.total_sales - previous_year.total_sales) / previous_year.total_sales) * 100 AS DECIMAL(10,2)) AS Percentage_Growth
FROM YearlySales current_year
LEFT JOIN YearlySales previous_year 
    ON current_year.order_year = previous_year.order_year + 1
ORDER BY Current_Year;
WITH RegionSales AS (
    SELECT 
        region,
        YEAR(order_date) AS order_year,
        SUM(sale_price) AS total_sales
    FROM df_orders
    GROUP BY region, YEAR(order_date)
),
SalesComparison AS (
    SELECT 
        region,
        order_year,
        total_sales AS current_year_sales,
        LAG(total_sales) OVER (PARTITION BY region ORDER BY order_year) AS previous_year_sales
    FROM RegionSales
)
SELECT 
    region,
    order_year,
    current_year_sales,
    previous_year_sales,
    (current_year_sales - previous_year_sales) AS sales_diff,
    CASE 
        WHEN previous_year_sales IS NULL THEN 0 
        ELSE CAST(((current_year_sales - previous_year_sales) / previous_year_sales) * 100 AS DECIMAL(10,2)) 
    END AS growth_percentage
FROM SalesComparison
ORDER BY region, order_year;

