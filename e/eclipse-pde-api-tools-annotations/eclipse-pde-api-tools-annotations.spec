%define _unpackaged_files_terminate_build 1

Name: eclipse-pde-api-tools-annotations
Version: 1.4.100
Release: alt1

Summary: Eclipse PDE API Tools annotations
License: EPL-2.0
Group: Development/Java
URL: https://eclipse.dev/pde/
VCS: https://github.com/eclipse-pde/eclipse.pde.git
BuildArch: noarch

Source0: %name-%version.tar
Source1: annotations.pom

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local

%description
Annotations that describe API restrictions in Eclipse bundles. Equinox
uses them at compile time, and PDE API Tools reads them when validating
the intended use of an API.

%prep
%setup
cp %SOURCE1 pom.xml
sed -i 's/\.qualifier$//' \
    apitools/org.eclipse.pde.api.tools.annotations/META-INF/MANIFEST.MF

%build
%mvn_build -s -j

%install
%mvn_install

%files -f .mfiles-org.eclipse.pde.api.tools.annotations
%doc LICENSE NOTICE

%changelog
* Wed Nov 25 2026 Ivan Khanas <xeno@altlinux.org> 1.4.100-alt1
- Initial build for ALT.
