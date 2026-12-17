async def eloquent_confessor(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if primary_player.get_number() == game_update_string[1]:
            if primary_player.spend_faith_given_pos(planet_pos, unit_pos, 1):
                if og_num == 1:
                    self.p1.exhaust_given_pos(og_pla, og_pos, card_effect=True)
                else:
                    self.p2.exhaust_given_pos(og_pla, og_pos, card_effect=True)
                self.delete_reaction()
