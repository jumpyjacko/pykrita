#
#  SPDX-License-Identifier: GPL-3.0-or-later
#

from krita import DockWidgetFactory, DockWidgetFactoryBase
from .brush_size_docker import BrushSizeDocker


Application.addDockWidgetFactory(
    DockWidgetFactory("brush_size_docker",
                      DockWidgetFactoryBase.DockRight,
                      BrushSizeDocker))
