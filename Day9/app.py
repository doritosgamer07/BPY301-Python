import base64
import io
import sqlite3

import pandas as pd
from flask import Flask, render_template,jsonify,request
from matplotlib.figure import Figure