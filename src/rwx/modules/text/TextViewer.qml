pragma ComponentBehavior: Bound

import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

import Rwx.Base

Rectangle {
    id: root

    required property var controller

    property Component statusRight: Component {
        RowLayout {
            spacing: 0

            StatusLabel {
                Layout.fillHeight: true
                text: root.controller.encoding.toUpperCase()
            }

            StatusLabel {
                Layout.fillHeight: true
                text: root.controller.lineBreak
            }
        }
    }

    color: "transparent"

    StackLayout {
        anchors.fill: parent
        currentIndex: {
            if (root.controller.loading)
                return 0;
            if (root.controller.error)
                return 1;
            return 2;
        }

        Label {
            Layout.alignment: Qt.AlignCenter

            text: `Loading file\n${root.controller.info.path}`
            font: editor.font
            horizontalAlignment: Text.AlignHCenter
            verticalAlignment: Text.AlignVCenter
        }

        Label {
            Layout.alignment: Qt.AlignCenter

            text: `Error while loading a file\n${root.controller.error}`
            font: editor.font
            horizontalAlignment: Text.AlignHCenter
            verticalAlignment: Text.AlignVCenter
        }

        RowLayout {
            Flickable {
                id: lnumFlickable

                Layout.fillHeight: true
                Layout.preferredWidth:
                    fontMetrics.averageCharacterWidth * Math.max(Math.floor(Math.log10(editor.lineCount))+1, 3) + 10

                interactive: false
                contentY: editorFlickable.contentY

                Label {
                    anchors.right: parent.right
                    rightPadding: 10
                    horizontalAlignment: Text.AlignRight
                    font: editor.font

                    text: {
                        let lnum = "";
                        for (let i = 1; i <= editor.lineCount; i++) {
                            lnum += i + "\n";
                        }

                        return lnum.trim();
                    }
                }
            }

            Flickable {
                id: editorFlickable

                Layout.fillHeight: true
                Layout.fillWidth: true

                boundsBehavior: Flickable.StopAtBounds

                TextArea.flickable: TextArea {
                    id: editor

                    topPadding: 0
                    leftPadding: 0

                    antialiasing: true
                    background: null
                    focus: false
                    renderType: Text.QtRendering
                    selectByMouse: true

                    font.family: "monospace"
                    text: root.controller.content
                    textFormat: TextEdit.PlainText
                }

                FontMetrics {
                    id: fontMetrics
                    font: editor.font
                }
            }
        }

        ListView {
            model: root.controller.contentLines
            clip: true

            delegate: Label {
                required property string textContent
                text: textContent
                font.family: "monospace"
            }
        }
    }


    Component.onCompleted: {
        root.controller.load();
    }
}
