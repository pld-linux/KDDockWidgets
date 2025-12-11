#
# Conditional build:
%bcond_with	tests		# build with tests
%define		kdeframever	6.20
%define		qtver		5.15.2
%define		kfname		purpose

Summary:	Qt dock widget library
Name:		KDDockWidgets
Version:	2.4.0
Release:	1
License:	BSD-3-Clause GPLv2 GPLv3 FlutterBSD MIT
Group:		X11/Libraries
Source0:	https://github.com/KDAB/KDDockWidgets/releases/download/v%{version}/kddockwidgets-%{version}.tar.gz
# Source0-md5:	6ad73ca8501c207d99116210054814aa
URL:		https://github.com/KDAB/KDDockWidgets
BuildRequires:	Qt6Core-devel >= %{qtver}
BuildRequires:	Qt6Test-devel >= %{qtver}
BuildRequires:	cmake >= 3.16
BuildRequires:	ninja
BuildRequires:	rpmbuild(macros) >= 1.164
BuildRequires:	tar >= 1:1.22
BuildRequires:	xz
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%define		qt6dir		%{_libdir}/qt6

%description
`KDDockWidgets` is a Qt dock widget library written by KDAB, suitable
for replacing `QDockWidget` and implementing advanced functionalities
missing in Qt.

Although `KDDockWidgets` is ready to be used out of the box, it can
also be seen as a framework to allow building very tailored custom
docking systems. It tries to expose every internal widget and every
knob for the app developer to tune.

%package devel
Summary:	Header files for %{name} development
Summary(pl.UTF-8):	Pliki nagłówkowe dla programistów używających %{kfname}
Group:		X11/Development/Libraries
Requires:	%{name} = %{version}-%{release}

%description devel
Header files for %{name} development.

%description devel -l pl.UTF-8
Pliki nagłówkowe dla programistów używających %{name}.

%prep
%setup -q

%build
%cmake -B build \
	-G Ninja \
	%{!?with_tests:-DBUILD_TESTING=OFF} \
	-DKDE_INSTALL_USE_QT_SYS_PATHS=ON

%ninja_build -C build

%if %{with tests}
%ninja_build -C build test
%endif


%install
rm -rf $RPM_BUILD_ROOT
%ninja_install -C build

%clean
rm -rf $RPM_BUILD_ROOT

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%defattr(644,root,root,755)
%doc README.md README-QtQuick.md README-porting.md README-troubleshooting
%{_libdir}/libkddockwidgets-qt6.so.*.*
%ghost %{_libdir}/libkddockwidgets-qt6.so.3

%files devel
%defattr(644,root,root,755)
%{_includedir}/kddockwidgets-qt6
%{_libdir}/cmake/KDDockWidgets-qt6
%{_libdir}/libkddockwidgets-qt6.so
%{_libdir}/qt6/mkspecs/modules/qt_KDDockWidgets.pri
