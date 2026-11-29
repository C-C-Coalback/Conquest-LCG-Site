async def order_of_the_crimson_oath(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if game_update_string[1] == primary_player.number:
            if primary_player.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
                primary_player.increase_faith_given_pos(planet_pos, unit_pos, 1)
                reaction.misc_counter = reaction.misc_counter - 1
                if reaction.misc_counter < 1:
                    self.delete_reaction()
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  current_reaction + " can only target army units.")
