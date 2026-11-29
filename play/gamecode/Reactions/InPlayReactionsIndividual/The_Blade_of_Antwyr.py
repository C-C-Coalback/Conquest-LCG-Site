async def the_blade_of_antwyr(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if game_update_string[1] == primary_player.number:
            if planet_pos in reaction.misc_misc:
                reaction.misc_misc.remove(planet_pos)
                primary_player.increase_faith_given_pos(planet_pos, unit_pos, 1)
                if not reaction.misc_misc:
                    self.delete_reaction()
