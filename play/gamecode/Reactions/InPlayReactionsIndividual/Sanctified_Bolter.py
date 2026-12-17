async def sanctified_bolter(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if planet_pos == og_pla:
            if player_owning_card.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
                player_owning_card.increase_faith_given_pos(planet_pos, unit_pos, 1)
                reaction.misc_counter += 1
                if reaction.misc_counter > 1:
                    self.delete_reaction()
