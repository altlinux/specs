%define _unpackaged_files_terminate_build 1

Name: tribuo
Version: 4.3.2
Release: alt1

Summary: Machine learning libraries for Java
License: Apache-2.0
Group: Development/Java
URL: https://tribuo.org/
VCS: https://github.com/oracle/tribuo.git
Source: %name-%version.tar
BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: maven-surefire-provider-junit5
BuildRequires: mvn(com.google.protobuf:protobuf-java)
BuildRequires: mvn(com.opencsv:opencsv)
BuildRequires: mvn(com.oracle.labs.olcut:olcut-core)
BuildRequires: mvn(com.oracle.labs.olcut:olcut-config-protobuf)
BuildRequires: mvn(org.apache.commons:commons-lang3)
BuildRequires: mvn(org.apache.maven.plugins:maven-assembly-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-javadoc-plugin)
BuildRequires: mvn(org.codehaus.mojo:templating-maven-plugin)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter)

%description
Tribuo provides Java libraries for building and evaluating machine learning
models. This package contains the parent Maven POM.

%package core
Summary: Core model types, trainers and datasets for Tribuo
Group: Development/Java

%description core
Core model types, trainers and datasets for the Tribuo machine learning library.

%package data
Summary: CSV and columnar data loaders for Tribuo
Group: Development/Java

%description data
CSV and columnar data loaders for the Tribuo machine learning library.

%package math
Summary: Linear algebra and numerical operations for Tribuo
Group: Development/Java

%description math
Linear algebra and numerical operations for the Tribuo machine learning library.

%package classification-core
Summary: Classification interfaces and evaluation for Tribuo
Group: Development/Java

%description classification-core
Classification interfaces and evaluation for the Tribuo machine learning library.

%package classification-tree
Summary: Decision tree classifiers for Tribuo
Group: Development/Java

%description classification-tree
Decision tree classifiers for the Tribuo machine learning library.

%package common-tree
Summary: Shared decision tree implementations for Tribuo
Group: Development/Java

%description common-tree
Shared decision tree implementations for the Tribuo machine learning library.

%package onnx
Summary: ONNX model export utilities for Tribuo
Group: Development/Java

%description onnx
ONNX model export utilities for the Tribuo machine learning library.

%package tokenization
Summary: Text tokenization utilities for Tribuo
Group: Development/Java

%description tokenization
Text tokenization utilities for the Tribuo machine learning library.

%package tests
Summary: Shared Tribuo test fixtures
Group: Development/Java

%description tests
Test classes reused by the Tribuo modules.

%package javadoc
Summary: API documentation for Tribuo
Group: Development/Documentation

%description javadoc
API documentation for the Tribuo Java modules.

%prep
%setup
%pom_xpath_set '/pom:project/pom:properties/pom:junit.version' 5.14.4
%pom_xpath_set '/pom:project/pom:properties/pom:opencsv.version' 5.12.0
%pom_xpath_set '/pom:project/pom:properties/pom:protobuf.version' 4.36.2
%pom_xpath_set '/pom:project/pom:dependencies/pom:dependency[pom:artifactId="commons-lang3"]/pom:version' 3.22.0 Data
%mvn_package :::sources: __noinstall
%mvn_package :tribuo
%mvn_package :tribuo-common
%mvn_package :tribuo-classification
%mvn_package :tribuo-util
%mvn_package org.tribuo:tribuo-core::tests: tests
%mvn_package :tribuo-core core
%mvn_package :tribuo-data data
%mvn_package :tribuo-math math
%mvn_package :tribuo-classification-core classification-core
%mvn_package :tribuo-classification-tree classification-tree
%mvn_package :tribuo-common-tree common-tree
%mvn_package :tribuo-util-onnx onnx
%mvn_package :tribuo-util-tokenization tokenization

%build
# Build the Java modules needed by Ghidra and their reactor dependencies.
# Separate native and cloud integrations require additional providers.
modules=:tribuo-core,:tribuo-data,:tribuo-math,:tribuo-classification-core,\
:tribuo-classification-tree,:tribuo-common-tree,:tribuo-util-onnx,\
:tribuo-util-tokenization
%mvn_build -s -- -pl "$modules" -am -Ddoclint=none

%install
%mvn_install

%files -f .mfiles
%doc LICENSE.txt Util/ONNXExport/src/main/java/ai/onnx/proto/NOTICE.md

%files core -f .mfiles-core

%files data -f .mfiles-data

%files math -f .mfiles-math

%files classification-core -f .mfiles-classification-core

%files classification-tree -f .mfiles-classification-tree

%files common-tree -f .mfiles-common-tree

%files onnx -f .mfiles-onnx

%files tokenization -f .mfiles-tokenization

%files tests -f .mfiles-tests

%files javadoc -f .mfiles-javadoc

%changelog
* Wed Dec 09 2026 Ivan Khanas <xeno@altlinux.org> 4.3.2-alt1
- Initial build for ALT.
