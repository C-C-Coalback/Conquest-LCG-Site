async def scavenging_run(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard, reaction, current_reaction):
    if chosen_discard == int(primary_player.number):
        card = primary_player.get_card_in_discard(pos_discard)
        if card.get_card_type() == "Attachment":
            primary_player.cards.append(card.get_name())
            del primary_player.discard[pos_discard]
            if not reaction.chosen_first_card:
                reaction.chosen_first_card = True
            else:
                self.delete_reaction()
