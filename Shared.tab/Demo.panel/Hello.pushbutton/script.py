# -*- coding: utf-8 -*-
'''Say hello to the current user. A minimal pyRevit demo.'''
from pyrevit import forms, HOST_APP

forms.alert('Hello, {}!'.format(HOST_APP.username), title='pyRevit Demo')
