async def brotherhood_justicar(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if planet_pos == og_pla:
            if game_update_string[1] == primary_player.get_number():
                primary_player.increase_faith_given_pos(planet_pos, unit_pos, 1)
                reaction.misc_counter += 1
                if reaction.misc_counter > 1:
                    self.mask_jain_zar_check_reactions(primary_player, secondary_player)
                    self.delete_reaction()
