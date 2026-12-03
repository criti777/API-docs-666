语音转写流式事件及错误事件。

## 语音转写

### response.transcription\_part.added

当转写内容新增部分时触发的事件。

item\_id string | 输出项 ID

response.transcription\_part.added.item\_id

所属输出项的唯一 ID。



output\_index integer | 输出项索引

response.transcription\_part.added.output\_index

所属输出项的列表索引。



part object | 转写部分

response.transcription\_part.added.part

所添加的转写部分。

type string | 类型

response.transcription\_part.added.part.type

转写片段类型。

取值固定为 transcription\_text。



chunks object[] | 音频小段

response.transcription\_part.added.part.chunks

当前片段对应的音频小段列表。

end\_time integer | 结束时间

response.transcription\_part.added.part.chunks.end\_time

片段结束时间（毫秒）



start\_time integer | 开始时间

response.transcription\_part.added.part.chunks.start\_time

片段开始时间（毫秒）



text string | 文字内容

response.transcription\_part.added.part.chunks.text

当前片段对应的文字内容。





text string | 转写文本

response.transcription\_part.added.part.text

当前片段的转写文本。





sequence\_number integer | 序列号

response.transcription\_part.added.sequence\_number

事件的序列号。



transcription\_index integer | 转写索引

response.transcription\_part.added.transcription\_index

所属转写片段的索引。



type string | 事件类型

response.transcription\_part.added.type

事件的类型，总是 response.transcription\_part.added





### response.transcription\_part.done

当转写部分完成时触发的事件。

item\_id string | 输出项 ID

response.transcription\_part.done.item\_id

所属输出项的唯一 ID。



output\_index integer | 输出项索引

response.transcription\_part.done.output\_index

所属输出项的列表索引。



part object | 转写部分

response.transcription\_part.done.part

已完成的转写部分。

type string | 类型

response.transcription\_part.done.part.type

转写片段类型。

取值固定为 transcription\_text。



chunks object[] | 音频小段

response.transcription\_part.done.part.chunks

当前片段对应的音频小段列表。

end\_time integer | 结束时间

response.transcription\_part.done.part.chunks.end\_time

片段结束时间（毫秒）



start\_time integer | 开始时间

response.transcription\_part.done.part.chunks.start\_time

片段开始时间（毫秒）



text string | 文字内容

response.transcription\_part.done.part.chunks.text

当前片段对应的文字内容。





text string | 转写文本

response.transcription\_part.done.part.text

当前片段的转写文本。





sequence\_number integer | 序列号

response.transcription\_part.done.sequence\_number

事件的序列号。



transcription\_index integer | 转写索引

response.transcription\_part.done.transcription\_index

所属转写片段的索引。



type string | 事件类型

response.transcription\_part.done.type

事件的类型，总是 response.transcription\_part.done





### response.transcription\_text.delta

当转写文本片段新增时触发的事件。

end\_time integer | 结束时间

response.transcription\_text.delta.end\_time

本段转写片段的结束时间，单位为毫秒。



item\_id string | 输出项 ID

response.transcription\_text.delta.item\_id

所属输出项的唯一 ID。



output\_index integer | 输出项索引

response.transcription\_text.delta.output\_index

所属输出项的列表索引。



sequence\_number integer | 序列号

response.transcription\_text.delta.sequence\_number

事件的序列号。



start\_time integer | 起始时间

response.transcription\_text.delta.start\_time

本段转写片段的起始时间，单位为毫秒。



transcription\_index integer | 转写索引

response.transcription\_text.delta.transcription\_index

所属转写片段的索引。



type string | 事件类型

response.transcription\_text.delta.type

事件的类型，总是 response.transcription\_text.delta



delta string | 转写增量

response.transcription\_text.delta.delta

新增的转写文本片段。





### response.transcription\_text.done

当转写文本内容完成时触发的事件。

chunks object[] | 音频片段

response.transcription\_text.done.chunks

与本段完整转写关联的音频片段。

end\_time integer | 结束时间

response.transcription\_text.done.chunks.end\_time

片段结束时间（毫秒）



start\_time integer | 开始时间

response.transcription\_text.done.chunks.start\_time

片段开始时间（毫秒）



text string | 文字内容

response.transcription\_text.done.chunks.text

当前片段对应的文字内容。





end\_time integer | 结束时间

response.transcription\_text.done.end\_time

本段转写片段的结束时间，单位为毫秒。



item\_id string | 输出项 ID

response.transcription\_text.done.item\_id

所属输出项的唯一 ID。



output\_index integer | 输出项索引

response.transcription\_text.done.output\_index

所属输出项的列表索引。



sequence\_number integer | 序列号

response.transcription\_text.done.sequence\_number

事件的序列号。



start\_time integer | 起始时间

response.transcription\_text.done.start\_time

本段转写片段的起始时间，单位为毫秒。



transcription\_index integer | 转写索引

response.transcription\_text.done.transcription\_index

所属转写片段的索引。



type string | 事件类型

response.transcription\_text.done.type

事件的类型，总是 response.transcription\_text.done



text string | 转写文本

response.transcription\_text.done.text

完整的转写文本内容。





## 错误事件

### error

发生错误时触发。

message string | 错误原因

error.message



sequence\_number integer | 序列号

error.sequence\_number

事件的序列号。



type string | 事件类型

error.type

事件的类型，总是 error



code string | 错误码

error.code



param string | 错误参数

error.param

导致错误的参数名。
