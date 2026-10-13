Name:		python-mattermostdriver
Version:	7.3.2
Release:	2
Source0:	https://files.pythonhosted.org/packages/source/m/mattermostdriver/mattermostdriver-%{version}.tar.gz
Summary:	A Python Mattermost Driver
URL:		https://pypi.org/project/mattermostdriver/
License:	MIT
Group:		Development/Python
BuildRequires:	python
BuildSystem:	python
BuildArch:	noarch

%description
A Python Mattermost Driver

%files
%{py_sitedir}/mattermostdriver
%{py_sitedir}/mattermostdriver-*.*-info
