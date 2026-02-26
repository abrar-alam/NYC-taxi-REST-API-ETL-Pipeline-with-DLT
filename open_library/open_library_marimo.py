import marimo

__generated_with = "0.20.2"
app = marimo.App(width="medium")


@app.cell
def _():
    return


@app.cell
def _():
    # %% imports & connection
    import duckdb
    import pandas as pd
    import altair as alt

    # adjust path if your DB is elsewhere
    con = duckdb.connect("open_library_pipeline.duckdb")
    return alt, con


@app.cell
def _(alt, con):
    # %% bar chart: books per author
    books_per_author = con.sql("""
        SELECT
            a.value AS author_name,
            COUNT(DISTINCT a._dlt_parent_id) AS book_count
        FROM open_library_pipeline_dataset.search_harry_potter__author_name a
        GROUP BY author_name
        ORDER BY book_count DESC
        LIMIT 20
    """).df()  # requires pandas

    bar_chart = (
        alt.Chart(books_per_author)
        .mark_bar()
        .encode(
            x=alt.X("author_name:N", sort="-y", title="Author"),
            y=alt.Y("book_count:Q", title="Number of books"),
            tooltip=["author_name", "book_count"],
        )
        .properties(width=800, height=400, title="Top 20 authors by number of books")
    )

    bar_chart
    return


@app.cell
def _(alt, con):
    # %% line chart: books over time
    books_over_time = con.sql("""
        SELECT
            first_publish_year AS year,
            COUNT(DISTINCT _dlt_id) AS book_count
        FROM open_library_pipeline_dataset.search_harry_potter
        WHERE first_publish_year IS NOT NULL
        GROUP BY year
        ORDER BY year
    """).df()

    line_chart = (
        alt.Chart(books_over_time)
        .mark_line(point=True)
        .encode(
            x=alt.X("year:O", title="First publish year"),
            y=alt.Y("book_count:Q", title="Number of books"),
            tooltip=["year", "book_count"],
        )
        .properties(width=800, height=400, title="Books over time (by first publish year)")
    )

    line_chart
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
