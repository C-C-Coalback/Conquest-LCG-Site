async def castellan_crowe(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if game_update_string[1] == primary_player.number:
            if primary_player.spend_faith_given_pos(planet_pos, unit_pos, 1):
                reaction.misc_counter += 1
                await self.send_update_message("Total faith spent: " + str(reaction.misc_counter))
