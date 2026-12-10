pragma ComponentBehavior: Bound

import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

import Rwx.Base

BaseViewer {
    id: root

    ListView {
        id: hexView
        anchors.fill: parent
        model: root.controller.rawBytes
        clip: true

        ScrollBar.vertical: ScrollBar {}

        delegate: Item {
            required property string offset
            required property var hexBytes
            required property var asciiBytes

            width: hexView.width
            height: hexRow.height

            HexRow {
                id: hexRow
                anchors.horizontalCenter: parent.horizontalCenter

                offset: parent.offset
                hexBytes: parent.hexBytes
                asciiBytes: parent.asciiBytes
            }
        }
    }

    FontMetrics {
        id: fm
        font.family: "monospace"
        font.pointSize: 12
    }
}
