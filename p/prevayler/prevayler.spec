%define _unpackaged_files_terminate_build 1

Name: prevayler
Version: 2.6
Release: alt1

Summary: Java object persistence library
License: BSD-3-Clause
Group: Development/Java
URL: https://prevayler.org/
VCS: https://github.com/jsampson/prevayler.git

Source0: %name-%version.tar
Patch0: 0001-prevayler-journal-tests.patch
Patch1: 0002-prevayler-facade-xml-tests.patch
Patch2: 0003-prevayler-disk-sync-recovery.patch

BuildArch: noarch
BuildRequires(pre): rpm-macros-java
BuildRequires: maven-local
BuildRequires: java-21-openjdk-devel
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(xpp3:xpp3_min)
BuildRequires: mvn(com.thoughtworks.xstream:xstream)
BuildRequires: mvn(org.apache.logging.log4j:log4j-1.2-api)
BuildRequires: mvn(commons-jxpath:commons-jxpath)

%description
Prevayler keeps a system of Java objects in memory and persists committed
transactions and snapshots. This package contains its Maven parent POMs.

%package core
Summary: Core in-memory persistence and journaling
Group: Development/Java

%description core
Core in-memory persistence and journaling for Prevayler.

%package factory
Summary: Factory and configuration for Prevayler
Group: Development/Java

%description factory
Factory and configuration for Prevayler.

%package tests
Summary: Reusable Prevayler test fixtures
Group: Development/Java

%description tests
Reusable Prevayler test fixtures for Prevayler.

%package facade
Summary: Facade API for persistent Java objects
Group: Development/Java

%description facade
Facade API for persistent Java objects for Prevayler.

%package log4j
Summary: Log4j integration
Group: Development/Java

%description log4j
Log4j integration for Prevayler.

%package memento
Summary: Memento storage module
Group: Development/Java

%description memento
Memento storage module for Prevayler.

%package xstream
Summary: XML snapshots with XStream
Group: Development/Java

%description xstream
XML snapshots with XStream for Prevayler.

%package mirror
Summary: Mirroring implementation used by the factory
Group: Development/Java

%description mirror
Mirroring implementation used by the factory for Prevayler.

%package examples
Summary: Prevayler examples and tutorials
Group: Development/Java

%description examples
Upstream examples, tutorials and scalability demos for Prevayler.

%package javadoc
Summary: API documentation for %name
Group: Development/Documentation

%description javadoc
API documentation for Prevayler.

%prep
%setup -q
%autopatch -p1
%pom_remove_parent
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-assembly-plugin
%pom_remove_plugin :maven-install-plugin
%pom_xpath_remove pom:build/pom:plugins/pom:plugin/pom:version
%pom_xpath_set 'pom:build/pom:plugins/pom:plugin[pom:artifactId="maven-compiler-plugin"]/pom:configuration/pom:source' 8
%pom_xpath_set 'pom:build/pom:plugins/pom:plugin[pom:artifactId="maven-compiler-plugin"]/pom:configuration/pom:target' 8
%pom_xpath_set 'pom:dependencyManagement/pom:dependencies/pom:dependency[pom:artifactId="junit"]/pom:version' 4.13.2
%pom_xpath_set 'pom:dependencyManagement/pom:dependencies/pom:dependency[pom:artifactId="xstream"]/pom:version' 1.4.19
%pom_change_dep log4j:log4j org.apache.logging.log4j:log4j-1.2-api:2.25.4 extras/log4j
%pom_xpath_set 'pom:dependencies/pom:dependency[pom:artifactId="commons-jxpath"]/pom:version' 1.4.0 demos/jxpath
%pom_xpath_set 'pom:dependencies/pom:dependency[pom:artifactId="junit"]/pom:version' 4.13.2 demos/tutorial
%pom_xpath_set 'pom:dependencies/pom:dependency[pom:artifactId="junit"]/pom:version' 4.13.2 extras/facade

%build
%mvn_file :prevayler-core prevayler/prevayler-core
%mvn_file :prevayler-factory prevayler/prevayler-factory
%mvn_package :extras-parent %name
%mvn_package :demos-parent %name
%mvn_package :spikes-parent %name
%mvn_package :prevayler-demo1 %name-examples
%mvn_package :prevayler-jxpath %name-examples
%mvn_package :prevayler-scalability %name-examples
%mvn_package :prevayler-tutorial %name-examples
%mvn_package :prevayler-mirror-tests __noinstall
%mvn_build -s -- -Dmaven.compiler.release=8 -Ddoclint=none

%install
%mvn_install

%files -f .mfiles-prevayler
%doc LICENSE.txt CHANGES.txt

%files core -f .mfiles-prevayler-core
%doc LICENSE.txt

%files factory -f .mfiles-prevayler-factory
%doc LICENSE.txt

%files tests -f .mfiles-prevayler-tests
%doc LICENSE.txt

%files facade -f .mfiles-prevayler-facade
%doc LICENSE.txt extras/facade/LICENSE

%files log4j -f .mfiles-prevayler-log4j
%doc LICENSE.txt

%files memento -f .mfiles-prevayler-memento
%doc LICENSE.txt

%files xstream -f .mfiles-prevayler-xstream
%doc LICENSE.txt

%files mirror -f .mfiles-prevayler-mirror
%doc LICENSE.txt

%files examples -f .mfiles-prevayler-examples
%doc LICENSE.txt

%files javadoc -f .mfiles-javadoc
%doc LICENSE.txt

%changelog
* Thu Dec 10 2026 Ivan Khanas <xeno@altlinux.org> 2.6-alt1
- Initial build for ALT.
