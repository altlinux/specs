%define _unpackaged_files_terminate_build 1

Name: phidias
Version: 0.3.7
Release: alt1

Summary: Java compiler adapter for OSGi environments
License: Apache-2.0
Group: Development/Java
URL: https://github.com/rotty3000/phidias
VCS: https://github.com/rotty3000/phidias.git
BuildArch: noarch

Source: %name-%version.tar
Patch: %name-system.patch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: xgradle
BuildRequires: java-21-openjdk-devel
BuildRequires: biz-aQute-bnd-gradle-plugins
BuildRequires: osgi-core

%description
Phidias provides Java compiler file managers that find classes and resources
through OSGi bundles and class loaders.

%prep
%setup
%autopatch -p1

%build
%gradle_publish

%install
%gradle_register --artifacts=phidias
%gradle_install

%check
%gradle_check

%files -f .mfiles
%doc src/main/resources/LICENSE.txt

%changelog
* Tue Dec 08 2026 Ivan Khanas <xeno@altlinux.org> 0.3.7-alt1
- Initial build for ALT.
