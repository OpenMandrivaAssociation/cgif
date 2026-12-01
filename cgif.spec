%define major 0
%define libname %mklibname cgif %{major}
%define devname %mklibname cgif -d

Name:		cgif
Version:	0.5.4
Release:	1
Summary:	Fast GIF encoder
Group:		System/Libraries
License:	MIT
URL:		https://github.com/dloebl/cgif
Source0:	https://github.com/dloebl/cgif/archive/v%{version}/%{name}-%{version}.tar.gz

BuildSystem:	meson
BuildOption:	-Ddefault_library=shared
# Examples are built so the checksum test can see their GIFs.
# install_examples stays off, so they are not packaged.

Requires:	%{libname} = %{EVRD}

%description
CGIF encodes GIF images and animations. It is a small C99 library
with a stable API. Image processors use it to write GIF files.

%package -n %{libname}
Summary:	Shared library for the CGIF encoder
Group:		System/Libraries

%description -n %{libname}
Shared library for encoding GIF images and animations.

%package -n %{devname}
Summary:	Development files for CGIF
Group:		Development/C
Requires:	%{libname} = %{EVRD}
Provides:	%{name}-devel = %{EVRD}

%description -n %{devname}
Header for building software against CGIF.

%prep
%autosetup -p1 -n %{name}-%{version}

%check
%meson_test

%files
%license LICENSE
%doc README.md AUTHORS

%files -n %{libname}
%{_libdir}/libcgif.so.%{major}*

%files -n %{devname}
%{_includedir}/cgif.h
%{_libdir}/libcgif.so
%{_libdir}/pkgconfig/cgif.pc
