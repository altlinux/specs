%define _unpackaged_files_terminate_build 1

Name: jetbrains-grazie-compat
Version: 0.8.108
Release: alt2

Summary: Grazie local spelling and its JVM libraries
License: Apache-2.0 AND MIT AND LGPL-3.0-or-later AND OGL-UK-3.0
Group: Development/Java
URL: https://packages.jetbrains.team/maven/p/grazi/grazie-platform-public

Source: %name-%version.tar
Source1: build.gradle
Source2: settings.gradle
Source3: CompatibilitySmoke.kt
Source4: LICENSE.java-string-similarity.txt
Source5: LICENSE.spacy.txt
Source6: LICENSE.perini-regex.txt
Patch0: 0001-Support-Russian-and-Ukrainian-prefixes.patch
Patch1: 0002-Support-Kotlin-durations-in-test-delays.patch
Patch2: 0003-Respect-known-phrase-ranges.patch
Patch3: 0004-Expose-suggestion-eligibility.patch
BuildArch: noarch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: java-21-openjdk-devel
BuildRequires: xgradle
BuildRequires: mvn(it.unimi.dsi:fastutil-core)
BuildRequires: mvn(org.apache.lucene:lucene-analysis-common)
BuildRequires: mvn(org.jetbrains:annotations)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-gradle-plugin)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-reflect)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-serialization-compiler-plugin-embeddable)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-stdlib)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-coroutines-core-jvm)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-coroutines-test-jvm)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-datetime-jvm)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-serialization-core-jvm)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-serialization-json-jvm)
BuildRequires: mvn(org.slf4j:slf4j-api)

%description
The Grazie local spell engine and the Grazie Platform libraries it uses.

%package client-attribute
Summary: Grazie client attributes
Group: Development/Java

%description client-attribute
Client attribute definitions for the Grazie platform.

%package client-common
Summary: Grazie client common types
Group: Development/Java

%description client-common
Shared request and client types for the Grazie platform.

%package model-auth
Summary: Grazie authentication model
Group: Development/Java

%description model-auth
Authentication data types for the Grazie platform.

%package model-cloud
Summary: Grazie cloud model
Group: Development/Java

%description model-cloud
Cloud service data types and exceptions for the Grazie platform.

%package model-common
Summary: Shared Grazie model and annotation types
Group: Development/Java

%description model-common
Shared Grazie model and annotation types.

%package model-gec
Summary: Grazie spelling and correction models
Group: Development/Java

%description model-gec
Grazie spelling and correction models.

%package model-text
Summary: Grazie text and range models
Group: Development/Java

%description model-text
Grazie text and range models.

%package nlp-common
Summary: Grazie text normalization utilities
Group: Development/Java

%description nlp-common
Grazie text normalization utilities.

%package nlp-langs
Summary: Grazie language and alphabet definitions
Group: Development/Java

%description nlp-langs
Grazie language and alphabet definitions.

%package nlp-patterns
Summary: Grazie text patterns and abbreviations
Group: Development/Java

%description nlp-patterns
Grazie text patterns and abbreviations.

%package nlp-phonetics
Summary: Grazie phonetic encoders
Group: Development/Java

%description nlp-phonetics
Grazie phonetic encoders.

%package nlp-similarity
Summary: Grazie string similarity metrics
Group: Development/Java

%description nlp-similarity
Grazie string similarity metrics.

%package nlp-tokenizer
Summary: Grazie word and sentence tokenizers
Group: Development/Java

%description nlp-tokenizer
Grazie word and sentence tokenizers.

%package swagger-annotations
Summary: Grazie API documentation annotations
Group: Development/Java

%description swagger-annotations
Grazie API documentation annotations.

%package utils-common
Summary: Grazie common Kotlin utilities
Group: Development/Java

%description utils-common
Grazie common Kotlin utilities.

%package utils-multiplatform
Summary: Grazie multiplatform annotations
Group: Development/Java

%description utils-multiplatform
Grazie multiplatform annotations.

%prep
%setup
%autopatch -p1
install -m 0644 %SOURCE1 %SOURCE2 .
install -Dm0644 %SOURCE3 compatibility-check/CompatibilitySmoke.kt
install -m 0644 %SOURCE4 %SOURCE5 %SOURCE6 .

%build
%gradle_publish

%install
%mvn_package ai.grazie.client:client-attribute-jvm client-attribute
%mvn_package ai.grazie.client:client-common-jvm client-common
%mvn_package ai.grazie.model:model-auth-jvm model-auth
%mvn_package ai.grazie.model:model-cloud-jvm model-cloud
%mvn_package ai.grazie.model:model-common-jvm model-common
%mvn_package ai.grazie.model:model-gec-jvm model-gec
%mvn_package ai.grazie.model:model-text-jvm model-text
%mvn_package ai.grazie.nlp:nlp-common-jvm nlp-common
%mvn_package ai.grazie.nlp:nlp-langs-jvm nlp-langs
%mvn_package ai.grazie.nlp:nlp-patterns-jvm nlp-patterns
%mvn_package ai.grazie.nlp:nlp-phonetics-jvm nlp-phonetics
%mvn_package ai.grazie.nlp:nlp-similarity-jvm nlp-similarity
%mvn_package ai.grazie.nlp:nlp-tokenizer-jvm nlp-tokenizer
%mvn_package ai.grazie.model:swagger-annotations-jvm swagger-annotations
%mvn_package ai.grazie.utils:utils-common-jvm utils-common
%mvn_package ai.grazie.utils:utils-multiplatform-jvm utils-multiplatform
%gradle_register
%gradle_install

%check
%__gradle :gec-spell-engine-local:compatibilityCheck --offline %_xgradleflags

%files -f .mfiles
%doc gec-spell-engine-local/META-INF/LICENSE.txt
%doc gec-spell-engine-local/META-INF/NOTICE.txt
%doc LICENSE.java-string-similarity.txt LICENSE.spacy.txt LICENSE.perini-regex.txt
%doc nlp-patterns-jvm/META-INF/*-OGL-UK-3.0.txt
%doc nlp-tokenizer-jvm/META-INF/LICENSE-*-3.0.txt
%doc nlp-tokenizer-jvm/META-INF/NOTICE-LanguageTool.txt

%files client-attribute -f .mfiles-client-attribute

%files client-common -f .mfiles-client-common

%files model-auth -f .mfiles-model-auth

%files model-cloud -f .mfiles-model-cloud

%files model-common -f .mfiles-model-common

%files model-gec -f .mfiles-model-gec

%files model-text -f .mfiles-model-text

%files nlp-common -f .mfiles-nlp-common

%files nlp-langs -f .mfiles-nlp-langs

%files nlp-patterns -f .mfiles-nlp-patterns

%files nlp-phonetics -f .mfiles-nlp-phonetics

%files nlp-similarity -f .mfiles-nlp-similarity

%files nlp-tokenizer -f .mfiles-nlp-tokenizer

%files swagger-annotations -f .mfiles-swagger-annotations

%files utils-common -f .mfiles-utils-common

%files utils-multiplatform -f .mfiles-utils-multiplatform

%changelog
* Mon Nov 30 2026 Ivan Khanas <xeno@altlinux.org> 0.8.108-alt2
- Package the client attribute module and its dependencies.

* Sat Nov 28 2026 Ivan Khanas <xeno@altlinux.org> 0.8.108-alt1
- Initial build for ALT.
