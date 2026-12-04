%define _unpackaged_files_terminate_build 1
%define maven3_version 3.0.2

Name: plexus-xml
Version: 4.2.1
Release: alt1

Summary: Plexus XML Utilities
License: Apache-2.0
Group: Development/Java
URL: https://codehaus-plexus.github.io/plexus-xml/
VCS: https://github.com/codehaus-plexus/plexus-xml
BuildArch: noarch

Source0: %name-%version.tar
Source1: %name-%maven3_version.tar

BuildRequires(pre): rpm-macros-java
BuildRequires: maven-local
BuildRequires: jpackage-default
BuildRequires: mvn(org.apache.maven:maven-api-xml:4.0.0-rc-7)
BuildRequires: mvn(org.apache.maven:maven-xml:4.0.0-rc-7)
BuildRequires: mvn(org.codehaus.plexus:plexus:pom:)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires: mvn(org.openjdk.jmh:jmh-core)
BuildRequires: mvn(org.openjdk.jmh:jmh-generator-annprocess)

%description
A collection of various utility classes to ease working with XML in Maven 3.
This library consists of XML classes (org.codehaus.plexus.util.xml)
that have been extracted from plexus-utils 3:
* plexus-utils 3 = plexus-utils 4 + plexus-xml 3.

%package compat4
Summary: Plexus XML utilities for Maven 4
Group: Development/Java

%description compat4
XML parsing and model conversion for clients of the Maven 4 XML API.

%javadoc_package

%prep
%setup -q -a 1
%mvn_package org.codehaus.plexus:plexus-xml compat4
%mvn_file org.codehaus.plexus:plexus-xml plexus-xml4/plexus-xml
%mvn_compat_version org.codehaus.plexus:plexus-xml %version

%build
pushd %name-%maven3_version
%mvn_build -s
popd
%mvn_build -s

%install
%mvn_install
%{!?_without_javadoc:mv %buildroot%_javadocdir/%name %buildroot%_javadocdir/%{name}4}
pushd %name-%maven3_version
%mvn_install
popd

cp %name-%maven3_version/.mfiles-javadoc .
%{!?_without_javadoc:echo '%_javadocdir/%{name}4' >> .mfiles-javadoc}

%files -f %name-%maven3_version/.mfiles-%name
%doc %name-%maven3_version/README.md
%doc %name-%maven3_version/NOTICE.txt %name-%maven3_version/LICENSE.txt

%files compat4 -f .mfiles-compat4

%changelog
* Tue Dec 01 2026 Ivan Khanas <xeno@altlinux.org> 4.2.1-alt1
- New version.

* Wed Mar 04 2026 Evgeniy Serov <scala@altlinux.org> 3.0.2-alt1.1
- Cosmetic fixes.

* Wed Feb 18 2026 Evgeniy Serov <scala@altlinux.org> 3.0.2-alt1
- Updated to 3.0.2.

* Wed Feb 19 2025 Anton Meleshnikov <alton@altlinux.org> 3.0.0-alt1
- Initial build for Sisyphus.
