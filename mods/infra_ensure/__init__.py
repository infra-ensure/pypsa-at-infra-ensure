# SPDX-FileCopyrightText: 2026 Infra-Ensure contributors
#
# SPDX-License-Identifier: MIT
# For license information, see the LICENSE.txt file in the project root.
"""
Infra-Ensure extensions of PyPSA-AT: industry elements and model coupling.

Orchestrators are re-exported here; ``mods/__init__.py`` stays untouched.
"""

from mods.infra_ensure.industry import scale_industrial_production

__all__ = ["scale_industrial_production"]
