#
# Conditional build:
%bcond_without	doc	# Sphinx documentation
%bcond_with	tests	# unit tests (incomplete dependencies)

Summary:	Oslo Configuration API
Summary(pl.UTF-8):	API do konfiguracji Oslo
Name:		python3-oslo.config
Version:	10.0.0
Release:	1
License:	Apache v2.0
Group:		Libraries/Python
#Source0Download: https://pypi.org/simple/oslo-config/
Source0:	https://files.pythonhosted.org/packages/source/o/oslo.config/oslo_config-%{version}.tar.gz
# Source0-md5:	cdf93ae0a801707f43bfc2d5b408b5e9
URL:		https://pypi.org/project/oslo.config/
BuildRequires:	python3-modules >= 1:3.9
BuildRequires:	python3-pbr >= 6.1.1
BuildRequires:	python3-setuptools
%if %{with tests}
BuildRequires:	python3-PyYAML >= 5.1
BuildRequires:	python3-fixtures >= 3.0.0
BuildRequires:	python3-netaddr >= 0.7.18
BuildRequires:	python3-oslo.i18n >= 3.15.3
BuildRequires:	python3-oslo.log >= 3.36.0
BuildRequires:	python3-oslotest >= 3.2.0
BuildRequires:	python3-requests >= 2.18.0
BuildRequires:	python3-requests-mock >= 1.5.0
BuildRequires:	python3-rfc3986 >= 1.2.0
BuildRequires:	python3-stestr >= 2.1.0
BuildRequires:	python3-stevedore >= 1.20.0
BuildRequires:	python3-testscenarios >= 0.4
BuildRequires:	python3-testtools >= 2.2.0
%endif
%if %{with doc}
BuildRequires:	python3-netaddr >= 0.7.18
BuildRequires:	python3-openstackdocstheme >= 1.20.0
BuildRequires:	python3-oslo.i18n >= 3.15.3
BuildRequires:	python3-reno >= 2.5.0
BuildRequires:	python3-rfc3986 >= 1.2.0
BuildRequires:	python3-sphinxcontrib-apidoc >= 0.2.0
BuildRequires:	sphinx-pdg-3 >= 1.8.0
%endif
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 1.714
Requires:	python3-modules >= 1:3.9
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
The Oslo configuration API supports parsing command line arguments and
.ini style configuration files.

%description -l pl.UTF-8
API konfiguracyjne Oslo obsługuje analizę argumentów linii poleceń
oraz plików konfiguracyjnych w stylu .ini.

%package apidocs
Summary:	API documentation for Python oslo.config module
Summary(pl.UTF-8):	Dokumentacja API modułu Pythona oslo.config
Group:		Documentation

%description apidocs
API documentation for Pythona oslo.config module.

%description apidocs -l pl.UTF-8
Dokumentacja API modułu Pythona oslo.config.

%prep
%setup -q -n oslo_config-%{version}

%build
%py3_build

%if %{with tests}
stestr-3 run
%endif

%if %{with doc}
PYTHONPATH=$(pwd) \
sphinx-build-3 -b html doc/source doc/build/html
%endif

%install
rm -rf $RPM_BUILD_ROOT

%py3_install

%{__mv} $RPM_BUILD_ROOT%{_bindir}/oslo-config-generator{,-3}
%{__mv} $RPM_BUILD_ROOT%{_bindir}/oslo-config-validator{,-3}
ln -sf oslo-config-validator-3 $RPM_BUILD_ROOT%{_bindir}/oslo-config-generator
ln -sf oslo-config-validator-3 $RPM_BUILD_ROOT%{_bindir}/oslo-config-validator

%{__rm} -r $RPM_BUILD_ROOT%{py3_sitescriptdir}/oslo_config/tests

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc AUTHORS ChangeLog README.rst
%attr(755,root,root) %{_bindir}/oslo-config-generator-3
%attr(755,root,root) %{_bindir}/oslo-config-validator-3
%{_bindir}/oslo-config-generator
%{_bindir}/oslo-config-validator
%{py3_sitescriptdir}/oslo_config
%{py3_sitescriptdir}/oslo.config-%{version}-py*.egg-info

%if %{with doc}
%files apidocs
%defattr(644,root,root,755)
%doc doc/build/html/{_static,cli,configuration,contributor,reference,*.html,*.js}
%endif
