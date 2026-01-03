import plotly.express as px

def interactive_plot(df):
    fig = px.histogram(df, x="listening_time", color="is_churned",
                       title="Listening Time vs Churn")
    fig.show()
