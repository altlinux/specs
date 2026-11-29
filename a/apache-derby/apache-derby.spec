Name: apache-derby
Version: 10.16.1.1
Release: alt1

Summary: Apache Derby embedded SQL database
License: Apache-2.0
Group: Databases
URL: https://db.apache.org/derby/
VCS: https://github.com/apache/derby.git
BuildArch: noarch

Source: %name-%version.tar
Patch0: 0001-Compile-Derby-Network-Server-with-the-system-Servlet.patch
Patch1: 0002-Support-the-JavaCC-7-token-factory-in-the-Derby-SQL-.patch
Patch2: 0003-Implement-the-JavaCC-7-character-stream-controls-in-.patch

BuildRequires(pre): rpm-macros-java
BuildRequires: ant
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(jakarta.servlet:jakarta.servlet-api:4.0.4)
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(net.java.dev.javacc:javacc)
BuildRequires: mvn(org.apache:apache:pom:)

%description
Apache Derby is a relational database implemented in Java.
This package provides the embedded engine and its Maven project POM.

%package client
Summary: Apache Derby network client
Group: Databases

%description client
JDBC client for applications connected to Derby Network Server.

%package net
Summary: Apache Derby Network Server
Group: Databases

%description net
Server for remote JDBC connections to Derby databases.

%package shared
Summary: Shared Apache Derby JDBC components
Group: Development/Java

%description shared
Common classes used by the Derby database engine and network client.

%package tools
Summary: Command-line utilities for Apache Derby
Group: Databases

%description tools
The Derby ij, sysinfo and dblook tools and legacy JDBC driver entry points.

%package locales
Summary: Translated Apache Derby messages
Group: Databases

%description locales
Localized diagnostic messages for the Derby engine and client.

%prep
%setup
%autopatch -p1
find maven2 -name pom.xml -exec sed -i 's/ALPHA_VERSION/%version/g' {} +

%build
servlet=%_javadir/jakarta-servlet-javax4/jakarta.servlet-api-4.0.4.jar
# The separate Lucene tools require the old Lucene 4 API.
JAVA_HOME=%_jvmdir/java-21-openjdk \
    ant -q -Djavacc=%_javadir/javacc.jar -Djunit=%_javadir/junit.jar \
    -Dservlet24="$servlet" -Dderby.jar.dir="$PWD/jars" \
    checkCompilerLevel storeless drda versioninfo localeinfo \
    derbysharedjar derbyjar derbyclientjar derbynetjar derbytoolsjar \
    derbylocalejars

%install
%mvn_package :derbyclient client
%mvn_package :derbynet net
%mvn_package :derbyshared shared
%mvn_package :derbytools tools
%mvn_artifact maven2/pom.xml
%mvn_artifact maven2/engine/pom.xml jars/derby.jar
%mvn_artifact maven2/client/pom.xml jars/derbyclient.jar
%mvn_artifact maven2/net/pom.xml jars/derbynet.jar
%mvn_artifact maven2/commons/pom.xml jars/derbyshared.jar
%mvn_artifact maven2/tools/pom.xml jars/derbytools.jar
for dir in maven2/derbyLocale_*; do
    locale=${dir##*/}
    %mvn_package "org.apache.derby:$locale" locales
    %mvn_artifact "$dir/pom.xml" "jars/$locale.jar"
done
%mvn_install

%files -f .mfiles
%doc LICENSE NOTICE README

%files client -f .mfiles-client

%files net -f .mfiles-net

%files shared -f .mfiles-shared

%files tools -f .mfiles-tools

%files locales -f .mfiles-locales

%changelog
* Tue Nov 24 2026 Ivan Khanas <xeno@altlinux.org> 10.16.1.1-alt1
- Initial build for ALT.
