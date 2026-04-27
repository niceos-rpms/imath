%bcond_without tests
%bcond_without docs
%bcond_with     32bit


%global srcname      Imath
%global sover        29
%global pyver_under  %(%{python3} -Esc "import sys; sys.stdout.write('{0.major}_{0.minor}'.format(sys.version_info))")

Name:           imath
Version:        3.1.12
Release:        1%{?dist}
Summary:        C++ math library for graphics
Summary(ru):    C++ библиотека математики для графики
License:        BSD-3-Clause
URL:            https://github.com/AcademySoftwareFoundation/Imath
Source0:        https://github.com/AcademySoftwareFoundation/%{srcname}/archive/v%{version}/%{srcname}-%{version}.tar.gz
Patch0:         imath-python-test.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  boost-devel
BuildRequires:  cmake
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  python3-devel

%if %{with docs}
BuildRequires:  doxygen
BuildRequires:  python3-breathe
BuildRequires:  python3-sphinx
%endif

%description
Imath is a light-weight and efficient C++ library providing 2D/3D vectors,
matrices and other mathematical primitives commonly used in computer graphics,
including the 16-bit floating-point “half” type.

%description -l ru
Imath — лёгкая и производительная C++ библиотека с реализацией 2D/3D векторов,
матриц и других математических примитивов, часто используемых в компьютерной
графике, включая 16-битный тип с плавающей запятой “half”.

%package        -n python3-%{name}
Summary:        Python bindings for Imath
Summary(ru):    Python-привязки для Imath
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    -n python3-%{name}
Python bindings for the Imath library.

%description -l ru -n python3-%{name}
Python-привязки для библиотеки Imath.

%package        devel
Summary:        Development files for Imath
Summary(ru):    Файлы для разработки Imath
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       python3-%{name}%{?_isa} = %{version}-%{release}

%description -n %{name}-devel
Header files, pkg-config metadata and CMake configuration files for Imath.

%description -l ru -n %{name}-devel
Заголовочные файлы, метаданные pkg-config и CMake-конфиги для Imath.

%if %{with 32bit}
%package_32bit
%endif

%prep
%autosetup -n %{srcname}-%{version} -p1

%build
%cmake \
    -DPYTHON:BOOL=ON \
%if %{with docs}
    -DDOCS:BOOL=ON \
    -DINSTALL_DOCS:BOOL=OFF
%else
    -DDOCS:BOOL=OFF \
    -DINSTALL_DOCS:BOOL=OFF
%endif
%cmake_build

%if %{with 32bit}
%cmake32 \
    -DPYTHON:BOOL=OFF \
    -DDOCS:BOOL=OFF \
    -DINSTALL_DOCS:BOOL=OFF \
    -DDOCS:BOOL=OFF \
    -DINSTALL_DOCS:BOOL=OFF
%cmake32_build
%endif

%install
%cmake_install
%if %{with 32bit}
%cmake32_install
%endif
%{_fixperms} %{buildroot}/*

%check
%if %{with tests}
%ctest
%endif

%ldconfig_scriptlets

%files
%license LICENSE.md
%doc CHANGES.md CODE_OF_CONDUCT.md CONTRIBUTING.md CONTRIBUTORS.md README.md SECURITY.md
%{_libdir}/libImath-3_1.so.%{sover}*

%files -n python3-%{name}
%{_libdir}/libPyImath_Python%{pyver_under}-3_1.so.%{sover}*
%{python3_sitearch}/imath.so
%{python3_sitearch}/imathnumpy.so

%files devel
%{_includedir}/Imath/
%{_libdir}/pkgconfig/Imath.pc
%{_libdir}/pkgconfig/PyImath.pc
%{_libdir}/cmake/Imath/
%{_libdir}/libImath.so
%{_libdir}/libImath-3_1.so
%{_libdir}/libPyImath_Python%{pyver_under}-3_1.so

%if %{with 32bit}
%files_32bit
%endif

%changelog
* Mon Jan 12 2026 NiceOS Team <niceos@ncsgp.ru> - 3.1.12-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
