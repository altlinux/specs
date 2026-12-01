%define _unpackaged_files_terminate_build 1

Name: jetbrains-grazie-nlp
Version: 0.9.12
Release: alt1

Summary: Grazie local spelling and language processing
License: Unknown
Group: Development/Java
URL: https://packages.jetbrains.team/maven/p/grazi/grazie-platform-public

Source: %name-%version.tar
Source1: build.gradle
Source2: settings.gradle
BuildArch: noarch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: java-21-openjdk-devel
BuildRequires: xgradle
# Select Platform while Compat also supplies these Maven coordinates.
BuildRequires: jetbrains-grazie-platform-model-gec
BuildRequires: mvn(ai.grazie.model:model-gec-jvm)
BuildRequires: mvn(ai.grazie.model:model-text-jvm)
BuildRequires: mvn(ai.grazie.nlp:nlp-langs-jvm)
BuildRequires: mvn(ai.grazie.utils:utils-common-jvm)
BuildRequires: mvn(io.github.oshai:kotlin-logging-jvm)
BuildRequires: mvn(org.apache.lucene:lucene-analysis-common)
BuildRequires: mvn(org.jetbrains:annotations)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-gradle-plugin)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-stdlib)

%description
Local Grazie spelling and language processing libraries for JetBrains IDEs.
This package contains the local spell engine.

%package common
Summary: Grazie text normalization utilities
Group: Development/Java

%description common
Text normalization and character handling utilities for Grazie NLP.

%package patterns
Summary: Grazie text matching patterns
Group: Development/Java

%description patterns
Pattern matching and prefix detection for Grazie NLP.

%package tokenizer
Summary: Grazie word and sentence tokenizers
Group: Development/Java

%description tokenizer
Tokenizers and retokenizers for words, sentences and text fragments.

%package detect
Summary: Grazie language detection
Group: Development/Java

%description detect
Language detection and its dictionaries, n-gram tables and Bloom filters.

%package gec-util
Summary: Grazie grammar correction utilities
Group: Development/Java

%description gec-util
Utilities for combining and processing grammar correction results.

%prep
%setup
install -m 0644 %SOURCE1 %SOURCE2 .

%build
%gradle_publish

%install
# The 0.8.256 platform also provides nlp-common-jvm.
%mvn_compat_version ai.grazie.nlp:nlp-common-jvm %version
%mvn_package ai.grazie.nlp:nlp-common-jvm common
%mvn_package ai.grazie.nlp:nlp-patterns-jvm patterns
%mvn_package ai.grazie.nlp:nlp-tokenizer-jvm tokenizer
%mvn_package ai.grazie.nlp:nlp-detect-jvm detect
%mvn_package ai.grazie.gec:gec-util gec-util
%gradle_register
%gradle_install

%files -f .mfiles

%files common -f .mfiles-common

%files patterns -f .mfiles-patterns

%files tokenizer -f .mfiles-tokenizer

%files detect -f .mfiles-detect

%files gec-util -f .mfiles-gec-util

%changelog
* Fri Nov 27 2026 Ivan Khanas <xeno@altlinux.org> 0.9.12-alt1
- Initial build for ALT.
