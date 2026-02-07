import streamlit as st
from graphviz import Digraph


def show_dependency_graph(edges):
    dot = Digraph()

    for prereq, subject in edges:
        dot.node(prereq, prereq)
        dot.node(subject, subject)
        dot.edge(prereq, subject)

    st.graphviz_chart(dot)
