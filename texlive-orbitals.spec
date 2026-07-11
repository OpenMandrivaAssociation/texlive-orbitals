%global tl_name orbitals
%global tl_revision 79170

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.0
Release:	%{tl_revision}.1
Summary:	Atomic subshell / orbital-box diagrams for LaTeX, with automatic electron fil...
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/graphics/pgf/contrib/orbitals
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/orbitals.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/orbitals.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
orbitals draws the familiar box-and-arrow notation for atomic subshells
(s, p, d, f). You give only the principal quantum number, the subshell
letter and the number of electrons; the package fills the boxes
automatically (one spin-up arrow per box first, then pairing),
reproducing the high-spin free-atom ground state. It can draw: a single
subshell (suborbital) a row of subshells (electronconfig) a valence
configuration with a noble-gas core (atomconfig) an empty transition-
series template (transitionseries) Every diagram can be scaled and
placed inline in running text. Colours, box size, spacing and arrow
shape are configurable.

