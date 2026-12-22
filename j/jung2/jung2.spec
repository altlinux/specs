# Copyright (c) 2000-2010, JPackage Project
# All rights reserved.
#
# Redistribution and use in source and binary forms, with or without
# modification, are permitted provided that the following conditions
# are met:
#
# 1. Redistributions of source code must retain the above copyright
#    notice, this list of conditions and the following disclaimer.
# 2. Redistributions in binary form must reproduce the above copyright
#    notice, this list of conditions and the following disclaimer in the
#    documentation and/or other materials provided with the
#    distribution.
# 3. Neither the name of the JPackage Project nor the names of its
#    contributors may be used to endorse or promote products derived
#    from this software without specific prior written permission.
#
# THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS
# "AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT
# LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR
# A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT
# OWNER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL,
# SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT
# LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE,
# DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY
# THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
# (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
# OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
#

%define _unpackaged_files_terminate_build 1

Name: jung2
Version: 2.1.1
Release: alt1
Epoch: 0

Summary: Java Universal Network/Graph Framework
License: BSD-3-Clause
Group: Development/Java
URL: https://github.com/jrtom/jung
VCS: https://github.com/jrtom/jung.git
BuildArch: noarch

Source: %name-%version.tar
Patch: jung2-junit-suite.patch

BuildRequires(pre): rpm-macros-java
BuildRequires: maven-local
BuildRequires: java-21-openjdk-devel
BuildRequires: mvn(com.google.guava:guava)
BuildRequires: mvn(junit:junit)

Requires: %name-api = %EVR
Requires: %name-algorithms = %EVR
Requires: %name-graph-impl = %EVR
Requires: %name-io = %EVR
Requires: %name-visualization = %EVR
Requires: %name-samples = %EVR

%description
JUNG provides Java APIs for representing, analyzing and visualizing networks.
It includes graph implementations, algorithms, readers and writers, Swing
visualization components and examples.

%package api
Summary: Graph and network interfaces for JUNG
Group: Development/Java

%description api
Common interfaces and test fixtures used by JUNG modules.

%package algorithms
Summary: Graph algorithms for JUNG
Group: Development/Java

%description algorithms
Graph algorithms and layouts for the Java Universal Network/Graph Framework.

%package graph-impl
Summary: Graph implementations for JUNG
Group: Development/Java

%description graph-impl
Directed and undirected graph implementations for JUNG.

%package io
Summary: Graph input and output for JUNG
Group: Development/Java

%description io
Readers and writers for graphs represented by JUNG.

%package visualization
Summary: Swing visualization components for JUNG
Group: Development/Java

%description visualization
Swing components for displaying and interacting with JUNG graphs.

%package samples
Summary: Example programs for JUNG
Group: Development/Java

%description samples
Example programs demonstrating the graph and visualization APIs.

%package javadoc
Summary: API documentation for JUNG
Group: Development/Documentation

%description javadoc
API documentation for the Java Universal Network/Graph Framework.

%prep
%setup
%patch -p1
%pom_xpath_set pom:properties/pom:java.version 1.8
%pom_xpath_remove "pom:profiles/pom:profile[pom:id='assembly']" jung-samples

%mvn_package :jung-api:jar:tests: api
%mvn_package :jung-api api
%mvn_package :jung-algorithms algorithms
%mvn_package :jung-graph-impl graph-impl
%mvn_package :jung-io io
%mvn_package :jung-visualization visualization
%mvn_package :jung-samples samples
%mvn_package :jung-parent

%mvn_file :jung-algorithms %name/algorithms
%mvn_file :jung-api %name/api
%mvn_file :jung-api:jar:tests: %name/api-tests
%mvn_file :jung-graph-impl %name/graph-impl
%mvn_file :jung-io %name/io
%mvn_file :jung-samples %name/samples
%mvn_file :jung-visualization %name/visualization

%build
export MAVEN_OPTS="$MAVEN_OPTS -Djava.awt.headless=true"
%mvn_build -s

%install
%mvn_install

%files -f .mfiles
%doc AUTHORS LICENSE README.md RELEASE.md

%files api -f .mfiles-api

%files algorithms -f .mfiles-algorithms

%files graph-impl -f .mfiles-graph-impl

%files io -f .mfiles-io

%files visualization -f .mfiles-visualization

%files samples -f .mfiles-samples

%files javadoc -f .mfiles-javadoc

%changelog
* Tue Dec 08 2026 Ivan Khanas <xeno@altlinux.org> 0:2.1.1-alt1
- New version.

* Thu Mar 15 2012 Igor Vlasenko <viy@altlinux.ru> 0:2.0.1-alt3_1jpp6
- fixed build

* Tue Feb 22 2011 Igor Vlasenko <viy@altlinux.ru> 0:2.0.1-alt2_1jpp6
- added maven2-plugin-resources dep

* Tue Feb 01 2011 Igor Vlasenko <viy@altlinux.ru> 0:2.0.1-alt1_1jpp6
- rebuild to restore plexus components info

