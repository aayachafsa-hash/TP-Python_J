def render_template(template:str,output_path:str,context:dict):
    lines=[]
    with open (template,"r") as f:
        for line in f:
            for key,val in context.items():
                line=line.replace("{{" + key + "}}" ,str(val))
            lines.append(line)
    with open(template,"w") as file:
        for line in lines:
            file.write(f"{line}\n")            

render_template("template.txt:","template.txt",{"nom":"Hafsa","age":20})            