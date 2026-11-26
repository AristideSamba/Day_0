
ft_list = ["Hello"]
ft_tuple = ("Hello", "toto")
ft_set ={"Hello", "Hello", "tutu!"}
ft_dict = {"Hello": "titi!"}

ft_list.append("World")
ft_tuple= (ft_tuple[0], "France")
ft_dict["Hello"] = "Itic Paris"

ft_paris={"Paris"}
ft_set= (ft_set - {"tutu!"}) | ft_paris

print(ft_list)
print(ft_tuple)
print(ft_set)
print(ft_dict)

