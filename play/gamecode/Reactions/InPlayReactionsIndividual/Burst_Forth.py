async def burst_forth(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if primary_player.get_number() == game_update_string[1] and reaction.misc_target_planet != planet_pos:
            card_type = primary_player.get_card_type_given_pos(planet_pos, unit_pos)
            if card_type == "Warlord" or card_type == "Synapse":
                primary_player.move_unit_to_planet(planet_pos, unit_pos, reaction.misc_target_planet)
                self.delete_reaction()
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  current_reaction + " can only target warlords and synapses.")
